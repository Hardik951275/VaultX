"""
VaultX Logging Configuration
"""

import logging
import sys
from pathlib import Path

from loguru import logger

# -----------------------------------------------------------------------------
# Create logs directory
# -----------------------------------------------------------------------------

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "vaultx.log"

# -----------------------------------------------------------------------------
# Remove default logger
# -----------------------------------------------------------------------------

logger.remove()

# -----------------------------------------------------------------------------
# Console Logger
# -----------------------------------------------------------------------------

logger.add(
    sys.stdout,
    level="INFO",
    colorize=True,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level: <8}</level> | "
           "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
           "<level>{message}</level>",
)

# -----------------------------------------------------------------------------
# File Logger
# -----------------------------------------------------------------------------

logger.add(
    LOG_FILE,
    level="DEBUG",
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    enqueue=True,
    backtrace=True,
    diagnose=True,
    format="{time:YYYY-MM-DD HH:mm:ss} | "
           "{level} | "
           "{name}:{function}:{line} | "
           "{message}",
)

# -----------------------------------------------------------------------------
# Intercept Standard Logging
# -----------------------------------------------------------------------------


class InterceptHandler(logging.Handler):
    def emit(self, record):
        logger_opt = logger.opt(depth=6, exception=record.exc_info)
        logger_opt.log(record.levelname, record.getMessage())


logging.basicConfig(
    handlers=[InterceptHandler()],
    level=logging.INFO,
)

# -----------------------------------------------------------------------------
# Export Logger
# -----------------------------------------------------------------------------

vault_logger = logger
