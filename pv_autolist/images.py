"""Product photo processing.

Two pipelines:

- Online listing: first 2 photos get background removal via rembg
  (PhotoRoom on Refresh), composited onto a 5%-padded white 2048 square.
  Remaining photos are centre-cropped square + resized to 2048.

- Retail listing: all photos centre-cropped square + 2048. No cutout.

Originals stay in INPUT_DIR; processed outputs land in FINAL_IMGS_DIR as
afront.jpg, back.jpg, detail_001.jpg, ... so Shopify orders them correctly
by filename.

The rembg session is created lazily on first call to cutout_rembg, then
memoised at module scope.
"""

import logging
import os
from pathlib import Path

import requests
from PIL import Image

from pv_autolist.paths import FINAL_IMGS_DIR, INPUT_DIR, TEMP_DIR

logger = logging.getLogger(__name__)

_TARGET = 2048
_PAD = 1.05
_VALID_EXTS = ('jpg', 'jpeg', 'png')

_rembg_session = None


def _resize_max(img: Image.Image, target: int = _TARGET) -> Image.Image:
    w, h = img.size
    if max(w, h) <= target:
        return img
    if w >= h:
        new_w = target
        new_h = round(h * target / w)
    else:
        new_h = target
        new_w = round(w * target / h)
    return img.resize((new_w, new_h), Image.LANCZOS)


def _centre_crop_square(img: Image.Image) -> Image.Image:
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    return img.crop((left, top, left + side, top + side))


def _compose_on_white_square(rgba: Image.Image) -> Image.Image:
    bbox = rgba.getbbox()
    if bbox is None:
        white = Image.new("RGB", (_TARGET, _TARGET), (255, 255, 255))
        return white
    cropped = rgba.crop(bbox)
    a = max(cropped.size)
    pad = (int(a * _PAD), int(a * _PAD))
    square = Image.new("RGB", pad, (255, 255, 255))
    offset = tuple((n - o) // 2 for n, o in zip(pad, cropped.size))
    square.paste(cropped, offset, cropped)
    return square.resize((_TARGET, _TARGET), Image.LANCZOS)


def _get_rembg_session():
    global _rembg_session
    if _rembg_session is None:
        from rembg import new_session
        logger.info("Creating rembg session (first call may download the model)")
        _rembg_session = new_session()  # default model: u2net
    return _rembg_session


def square_crop(src: Path, out_name: str) -> Path:
    """Centre-crop to square, resize to 2048, save as FINAL_IMGS_DIR/out_name."""
    src = Path(src)
    out = FINAL_IMGS_DIR / out_name
    with Image.open(src) as img:
        img = img.convert("RGB")
        squared = _centre_crop_square(img)
        result = squared.resize((_TARGET, _TARGET), Image.LANCZOS)
        result.save(out, format="JPEG", quality=90)
    return out


def cutout_rembg(src: Path, out_name: str) -> Path:
    """Background removal via rembg, composite on 5%-padded 2048 white square."""
    from rembg import remove

    src = Path(src)
    out = FINAL_IMGS_DIR / out_name
    session = _get_rembg_session()

    with Image.open(src) as raw:
        img = raw.convert("RGB")
        rgba = remove(img, session=session)
        if rgba.mode != "RGBA":
            rgba = rgba.convert("RGBA")
        result = _compose_on_white_square(rgba)
        result.save(out, format="JPEG", quality=90)
    return out


def cutout_photoroom(src: Path, out_name: str) -> Path:
    """Background removal via PhotoRoom segment API, composite on 5%-padded 2048 white square."""
    src = Path(src)
    out = FINAL_IMGS_DIR / out_name
    api_key = os.getenv("PHOTOROOM_API_KEY")
    if not api_key:
        raise RuntimeError("PHOTOROOM_API_KEY not set in environment / .env")

    with Image.open(src) as raw:
        img = raw.convert("RGB")
        resized = _resize_max(img, _TARGET)
        scratch = TEMP_DIR / f"photoroom_in_{os.getpid()}_{src.stem}.jpg"
        resized.save(scratch, format="JPEG", quality=92)

    try:
        with open(scratch, "rb") as fh:
            response = requests.post(
                "https://sdk.photoroom.com/v1/segment",
                headers={"x-api-key": api_key},
                files={"image_file": fh},
                timeout=60,
            )
        response.raise_for_status()
        cutout_path = TEMP_DIR / f"photoroom_out_{os.getpid()}_{src.stem}.png"
        with open(cutout_path, "wb") as fh:
            fh.write(response.content)
        try:
            with Image.open(cutout_path) as rgba:
                result = _compose_on_white_square(rgba.convert("RGBA"))
                result.save(out, format="JPEG", quality=90)
        finally:
            cutout_path.unlink(missing_ok=True)
    finally:
        scratch.unlink(missing_ok=True)
    return out


def rotate_in_place(path: Path, degrees: int = 90) -> Path:
    """Rotate the file at `path` by `degrees` clockwise (expand canvas)."""
    path = Path(path)
    with Image.open(path) as img:
        img = img.convert("RGB")
        rotated = img.rotate(-degrees, expand=True)
        rotated.save(path, format="JPEG", quality=90)
    return path


def _gather_inputs() -> list[Path]:
    paths = []
    for ext in _VALID_EXTS:
        paths.extend(INPUT_DIR.glob(f"*.{ext}"))
        paths.extend(INPUT_DIR.glob(f"*.{ext.upper()}"))
    seen = set()
    uniq = []
    for p in sorted(paths, key=lambda q: q.name.lower()):
        if p in seen:
            continue
        seen.add(p)
        uniq.append(p)
    return uniq


def _name_for_index(i: int) -> str:
    if i == 0:
        return "afront.jpg"
    if i == 1:
        return "back.jpg"
    return f"detail_{i - 1:03d}.jpg"


def process_listing(mode: str, on_progress=None) -> dict:
    """Orchestrate the full processing pipeline.

    Reads INPUT_DIR (sorted by filename), writes processed JPEGs to
    FINAL_IMGS_DIR. Returns a dict with keys "afront", "back", "details"
    (any of which may be missing if there weren't enough source images).

    Online mode: first 2 → BiRefNet; rest → square crop.
    Retail mode: all → square crop.
    """
    if mode not in ("online", "retail"):
        raise ValueError(f"unknown mode {mode!r}")

    inputs = _gather_inputs()
    result = {"details": []}
    total = len(inputs)
    if total == 0:
        return result

    for i, src in enumerate(inputs):
        out_name = _name_for_index(i)
        if on_progress is not None:
            on_progress(out_name, i, total)
        if mode == "online" and i < 2:
            try:
                out = cutout_rembg(src, out_name)
            except Exception:
                logger.exception("rembg failed on %s; falling back to square_crop", src)
                out = square_crop(src, out_name)
        else:
            out = square_crop(src, out_name)

        if i == 0:
            result["afront"] = out
        elif i == 1:
            result["back"] = out
        else:
            result["details"].append(out)

    return result
