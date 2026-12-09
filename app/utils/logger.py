import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parents[2] / "logs"
LOG_DIR.mkdir(exist_ok=True)

def get_logger(name: str = "employee_api") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

        app_file = logging.FileHandler(LOG_DIR / "app.log", encoding="utf-8")
        app_file.setFormatter(formatter)

        error_file = logging.FileHandler(LOG_DIR / "error.log", encoding="utf-8")
        error_file.setLevel(logging.ERROR)
        error_file.setFormatter(formatter)

        console = logging.StreamHandler()
        console.setFormatter(formatter)

        logger.addHandler(app_file)
        logger.addHandler(error_file)
        logger.addHandler(console)
    return logger