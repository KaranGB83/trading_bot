import logging
import os

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "trading_bot.log")

def setup_logger():
    """
    saving logs to a file named 'trading_bot.log' in the parent directory of the current file.
    """
    # Create a logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Create a file handler to write logs to a file
    if not logger.handlers:
        file_handler = logging.FileHandler(LOG_FILE)
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        file_handler.setFormatter(formatter) # Set the formatter for the file handler
        logger.addHandler(file_handler) # Add the file handler to the logger

    return logger

# Initialize the logger
logger = setup_logger()