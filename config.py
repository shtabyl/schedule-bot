import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DRY_RUN = os.environ.get("DRY_RUN", "0") == "1"

BASE_DIR = Path(__file__).resolve().parent

VK_TOKEN             = os.environ["VK_TOKEN"]
VK_GROUP_ID   = int(os.environ["VK_GROUP_ID"])
ACTION_URL           = os.environ["ACTION_URL"]
CALENDAR_INSTANCE    = os.environ["CALENDAR_INSTANCE"]
DB_PATH              = os.environ.get("DB_PATH", str(BASE_DIR / "schedule.db"))
LOG_LEVEL            = os.environ.get("LOG_LEVEL", "INFO")
TIMEZONE             = "Europe/Moscow"
VK_API_VERSION       = "5.199"

# --- Летний «тихий режим» ---
# С 1 июня по 1 сентября (включительно) бот не публикует ничего,
# чтобы не провоцировать отписки в межсезонье.
SILENT_MODE_START = (6, 1)   # (месяц, день) — 1 июня
SILENT_MODE_END   = (9, 1)   # (месяц, день) — 1 сентября