"""Shopify session + product operations."""

import datetime
import shopify
import os
import time
import requests
import logging
import json

from pv_autolist.paths import (
    TITLE_TAGS_PATH,
    INPUT_DIR,
    FINAL_IMGS_DIR)

from pv_autolist.config import LOCATION_IDS

_VALID_EXTS = ('jpg', 'jpeg', 'png')

logger = logging.getLogger(__name__)

# Per-shop env-var prefixes. "pv" reuses the original SHOPIFY_* names so the
# existing .env keeps working unchanged; "naughties" adds NAUGHTIES_SHOPIFY_*.
_SHOP_ENV = {
      "pv": ("SHOPIFY_SHOP", "SHOPIFY_CLIENT_ID", "SHOPIFY_CLIENT_SECRET"),
      "naughties": ("NAUGHTIES_SHOPIFY_SHOP", "NAUGHTIES_SHOPIFY_CLIENT_ID", "NAUGHTIES_SHOPIFY_CLIENT_SECRET"),
}

_token_cache: dict[str, tuple[str, float]] = {}


def _shop_creds(shop: str) -> tuple[str, str, str]:
      try:
            shop_key, id_key, secret_key = _SHOP_ENV[shop]
      except KeyError:
            raise ValueError(f"Unknown shop {shop!r}; expected one of {list(_SHOP_ENV)}")
      shop_name = os.getenv(shop_key)
      client_id = os.getenv(id_key)
      client_secret = os.getenv(secret_key)
      missing = [k for k, v in [(shop_key, shop_name), (id_key, client_id), (secret_key, client_secret)] if not v]
      if missing:
            raise RuntimeError(f"Missing env vars for shop {shop!r}: {', '.join(missing)}")
      return shop_name, client_id, client_secret


def _get_token(shop: str) -> str:
      cached = _token_cache.get(shop)
      if cached and time.time() < cached[1] - 60:
            return cached[0]

      shop_name, client_id, client_secret = _shop_creds(shop)
      response = requests.post(
            f"https://{shop_name}.myshopify.com/admin/oauth/access_token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                  "grant_type": "client_credentials",
                  "client_id": client_id,
                  "client_secret": client_secret},
            timeout=30)
      response.raise_for_status()
      data = response.json()
      _token_cache[shop] = (data["access_token"], time.time() + data["expires_in"])
      logger.info("Obtained %s token, expires in %s seconds.", shop, data["expires_in"])
      return data["access_token"]


def get_session(shop: str = "pv"):
      token = _get_token(shop)
      shop_name, _, _ = _shop_creds(shop)
      session = shopify.Session(f"{shop_name}.myshopify.com", "2024-04", token)
      shopify.ShopifyResource.activate_session(session)
      return session


def get_all_resources(resource_type, **kwargs):
      """Paginate every page of a Shopify resource into a single list."""
      if resource_type.count(**kwargs) == 0:
            return []
      resources = []
      page = resource_type.find(**kwargs)
      resources.extend(page)
      while page.has_next_page():
            try:
                  page = page.next_page()
            except Exception:
                  break
            resources.extend(page)
      return resources

def create_product(image_paths=None):
      with open(TITLE_TAGS_PATH, 'r') as f:
            properties = json.load(f)

      if image_paths is None:
            image_paths = []
            for ext in _VALID_EXTS:
                  image_paths.extend(FINAL_IMGS_DIR.glob(f"*.{ext}"))
            image_paths = sorted(image_paths, key=lambda p: p.name.lower())

      images = []
      for path in image_paths:
            image = shopify.Image()
            with open(path, "rb") as fh:
                  image.attach_image(fh.read(), filename=path.name)
            images.append(image)

      new_product = shopify.Product()
      new_product.title = properties['title']
      new_product.images = images
      new_product.tags = properties['tags']
      new_product.variants = [shopify.Variant({
            "price": str(properties['price']),
            "sku": str(properties['sku']),
            "inventory_management": "shopify",
      })]
      new_product.published_scope = 'global'
      new_product.status = 'draft'

      new_product.save()


def set_inventory(location_id: int) -> dict:
      with open(TITLE_TAGS_PATH, 'r') as f:
            properties = json.load(f)

      previous_id = int(properties['previous_id'])
      sku = str(properties['sku'])
      location_id = int(location_id)

      products = shopify.Product.find(since_id=previous_id)
      if not products:
            cutoff = (datetime.datetime.now() - datetime.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M:%S')
            products = shopify.Product.find(created_at_min=cutoff)
      if not products:
            raise RuntimeError(f"No products found since id {previous_id}")

      product = products[-1]
      variant = next((v for v in product.variants if v.sku == sku), None)
      if variant is None:
            raise RuntimeError(f"Variant with SKU {sku} not found in product {product.id}")

      logger.info("Product %s with SKU %s at location %s confirmed created.", product.id, sku, location_id)
      variant.barcode = str(product.id)[5:]
      shopify.InventoryLevel.set(location_id=location_id, inventory_item_id=variant.inventory_item_id, available=1)

      for other in LOCATION_IDS.values():
            if int(other) == location_id:
                  continue
            shopify.InventoryLevel.set(location_id=int(other), inventory_item_id=variant.inventory_item_id, available=0)

      variant.save()

      for directory in (INPUT_DIR, FINAL_IMGS_DIR):
            for ext in _VALID_EXTS:
                  for path in directory.glob(f"*.{ext}"):
                        path.unlink()
                  for path in directory.glob(f"*.{ext.upper()}"):
                        path.unlink()

      return {
            "shopify_id": product.id,
            "barcode": variant.barcode,
            "sku": variant.sku,
      }




