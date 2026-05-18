import logging
import os

def setup_logging(log_filename="bot.log"):
    """
    Sets up dual logging: 
    - DEBUG level and above goes to the specified log file.
    - INFO level and above goes to the console.
    """
    # Ensure directory exists for the log file
    log_dir = os.path.dirname(os.path.abspath(log_filename))
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    # Create root or app-specific logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Remove any existing handlers to prevent duplicate logs
    if logger.handlers:
        logger.handlers.clear()

    # Create formatters
    file_formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s (%(filename)s:%(lineno)d) - %(message)s"
    )
    console_formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s: %(message)s",
        datefmt="%H:%M:%S"
    )

    # File Handler
    try:
        file_handler = logging.FileHandler(log_filename, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        # Fallback if log file cannot be opened
        print(f"Warning: Could not create or write to log file {log_filename}: {e}")

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # Prevent logs from propagating to python's default root logger duplicate stream
    logger.propagate = False

    return logger

def get_logger():
    """
    Retrieves the trading bot logger instance.
    """
    return logging.getLogger("trading_bot")
