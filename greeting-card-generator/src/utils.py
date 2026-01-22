import logging
import sys
from pathlib import Path

def setup_logger(name: str = "CardGenerator"):
    """
    Sets up a logger with console output.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

def get_project_root() -> Path:
    """
    Returns the root directory of the project.
    Assumes this file is in src/
    """
    return Path(__file__).resolve().parent.parent

def sanitize_filename(filename: str) -> str:
    """
    Sanitize a string to be safe for use as a filename.
    """
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')).strip().replace(' ', '_')
