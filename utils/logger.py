from loguru import logger
import sys

# Remove default logger
logger.remove()

# Print logs in terminal
logger.add(
    sys.stdout,
    level="INFO",
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | <cyan>{message}</cyan>"
)

# Save logs to a file
logger.add(
    "logs/app.log",
    rotation="1 MB",
    retention="7 days",
    level="INFO"
)