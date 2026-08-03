"""
Brahma Engineering Engine (BEE)

core.logger

Central logging system for the BEE project.

Version:
    v0.1
"""

from pathlib import Path

from loguru import logger

# ---------------------------------------------------------------------
# Directories
# ---------------------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "bee.log"

# ---------------------------------------------------------------------
# Logger Configuration
# ---------------------------------------------------------------------

logger.remove()

# Console Logger
logger.add(
    sink=lambda msg: print(msg, end=""),
    level="INFO",
    colorize=True,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{module}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    ),
)

# File Logger
logger.add(
    LOG_FILE,
    level="DEBUG",
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    enqueue=True,
    backtrace=True,
    diagnose=True,
    encoding="utf-8",
    format=(
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level: <8} | "
        "{module}:{function}:{line} | "
        "{message}"
    ),
)

logger.info("BEE Logger Initialized")