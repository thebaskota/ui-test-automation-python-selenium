import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path

def get_logger(name=None, log_level=logging.DEBUG, log_dir="logs"):
    """
    Configures and returns a logger with file and console handlers.
    
    Args:
        name (str): Logger name (usually __name__ or self.__class__.__name__).
        log_level (int): Logging level (e.g., logging.DEBUG).
        log_dir (str): Directory to store log files.
    """
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    
    # Prevent duplicate handlers in Jupyter/IPython environments
    if logger.handlers:
        return logger
    
    # Create log directory if it doesn't exist
    Path(log_dir).mkdir(parents=True, exist_ok=True)
    
    # File handler with rotation (10 MB per file, keep 5 backups)
    file_handler = RotatingFileHandler(
        f"{log_dir}/automation.log",
        maxBytes=10*1024*1024,
        backupCount=5,
        encoding='utf-8'
    )
    file_handler.setLevel(log_level)
    
    # Console handler (stream to terminal)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)  # Only show INFO+ in console
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger
