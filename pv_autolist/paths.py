"""Central path resolution.

In-repo paths are anchored to this file so they work on any machine that
clones the repo. External / per-user paths come from the .env file next to
this module, with sensible in-repo defaults when not set.
"""
from pathlib import Path
import os

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(path):
        if not Path(path).exists():
            return
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

PACKAGE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PACKAGE_DIR.parent

load_dotenv(PACKAGE_DIR / ".env")

# In-repo paths (always relative to the repo — never overridden)
INPUT_DIR = PACKAGE_DIR / "input"
FINAL_IMGS_DIR = PACKAGE_DIR / "final_imgs"
TEMP_DIR = PACKAGE_DIR / "temp"
DICTS_DIR = PACKAGE_DIR / "dicts"
TITLE_TAGS_PATH = DICTS_DIR / "title_tags.json"

def _env_path(key, default):
    val = os.getenv(key)
    return Path(val) if val else default

# Per-user / external paths (override in .env)
STOCK_LIST_PATH = _env_path("STOCK_LIST_PATH", PROJECT_ROOT / "books" / "stock_list.csv")
GOOGLE_CREDENTIALS_PATH = _env_path("GOOGLE_CREDENTIALS_PATH", PROJECT_ROOT / "G_WS" / "credentials.json")
ORDERS_DIR = _env_path("ORDERS_DIR", PROJECT_ROOT / "books")

for _d in (INPUT_DIR, FINAL_IMGS_DIR, TEMP_DIR):
    _d.mkdir(parents=True, exist_ok=True)
