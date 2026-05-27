from datetime import datetime
from pathlib import Path

import json
import logging


# =========================================================
# Logging Configuration
# =========================================================

LOG_DIR = "logs"

Path(LOG_DIR).mkdir(
    parents=True,
    exist_ok=True,
)

LOG_FILE = f"{LOG_DIR}/system.log"


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


# =========================================================
# Logging Utility
# =========================================================

def log_event(
    level: str,
    message: str,
):
    """
    Centralized logging utility.
    """

    if level.lower() == "info":

        logging.info(message)

    elif level.lower() == "warning":

        logging.warning(message)

    elif level.lower() == "error":

        logging.error(message)

    else:

        logging.info(message)


# =========================================================
# Save JSON Utility
# =========================================================

def save_json(
    data: dict,
    file_path: str,
):
    """
    Save dictionary as JSON file.
    """

    with open(
        file_path,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
        )


# =========================================================
# Load JSON Utility
# =========================================================

def load_json(
    file_path: str,
):
    """
    Load JSON data from file.
    """

    with open(
        file_path,
        "r",
        encoding="utf-8",
    ) as file:

        data = json.load(file)

    return data


# =========================================================
# Timestamp Utility
# =========================================================

def get_timestamp():
    """
    Generate formatted timestamp.
    """

    return datetime.utcnow().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


# =========================================================
# File Validation Utility
# =========================================================

def validate_file(
    file_path: str,
):
    """
    Check whether file exists.
    """

    return Path(file_path).exists()