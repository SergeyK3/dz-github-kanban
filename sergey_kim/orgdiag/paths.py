from __future__ import annotations

import os
from pathlib import Path

# sergey_kim/ — корень данных (colabs, images, reports)
PACKAGE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PACKAGE_DIR.parent
COLABS_DIR = PROJECT_ROOT / "colabs"
PROMPTS_DIR = COLABS_DIR / "prompts"
MATRIX_FILE = COLABS_DIR / "matrix_defects.txt"
ENV_FILE = COLABS_DIR / ".env"
FONT_FILE = COLABS_DIR / "DejaVuSans.ttf"

# Репозиторий исходных оргсхем (переопределяется ORGDIAG_IMAGES_DIR в colabs/.env)
_DEFAULT_IMAGES_DIR = Path(
    r"D:\MyActivity\MyInfoBusiness\AiUnivercity\Stage2HR\kim_sergey\sergey_kim\images"
)


def _load_env_for_paths() -> None:
    if ENV_FILE.exists():
        try:
            from dotenv import load_dotenv

            load_dotenv(ENV_FILE, override=False)
        except ImportError:
            pass


def _resolve_images_dir() -> Path:
    _load_env_for_paths()
    raw = os.environ.get("ORGDIAG_IMAGES_DIR", "").strip()
    if raw:
        return Path(raw).resolve()
    if _DEFAULT_IMAGES_DIR.exists() or not (PROJECT_ROOT / "images").exists():
        return _DEFAULT_IMAGES_DIR.resolve()
    return (PROJECT_ROOT / "images").resolve()


IMAGES_DIR = _resolve_images_dir()
REPORTS_DIR = COLABS_DIR / "reports"
HTML_OUT_DIR = PROJECT_ROOT / "html_out"
CACHE_DIR = PROJECT_ROOT / "cache"
CASES_DIR = PROJECT_ROOT / "cases"


def resolve_path(path: str | Path, base: Path | None = None) -> Path:
    p = Path(path)
    if p.is_absolute():
        return p.resolve()
    root = base or PROJECT_ROOT
    return (root / p).resolve()


def find_up(filename: str, start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    while True:
        candidate = current / filename
        if candidate.exists():
            return candidate
        parent = current.parent
        if parent == current:
            break
        current = parent
    raise FileNotFoundError(f"Файл не найден: {filename} (искали от {start})")
