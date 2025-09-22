"""
Logging configuration for the Music Trend Analyzer.

This module provides centralized logging configuration with different levels
and formatters for console and file output.
"""

import logging
import os
from datetime import datetime
from typing import Optional


def setup_logger(
    name: str = "music_trend_analyzer",
    level: int = logging.INFO,
    log_file: Optional[str] = None,
    console_output: bool = True
) -> logging.Logger:
    """
    Set up a logger with both console and file handlers.
    
    Args:
        name: Logger name.
        level: Logging level (default: INFO).
        log_file: Optional log file path. If None, creates timestamped file.
        console_output: Whether to output to console (default: True).
        
    Returns:
        logging.Logger: Configured logger instance.
    """
    logger = logging.getLogger(name)
    
    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger
    
    logger.setLevel(level)
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
    )
    simple_formatter = logging.Formatter(
        '%(levelname)s: %(message)s'
    )
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        console_handler.setFormatter(simple_formatter)
        logger.addHandler(console_handler)
    
    # File handler
    if log_file is None:
        # Create logs directory if it doesn't exist
        os.makedirs('logs', exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_file = f'logs/music_trend_analyzer_{timestamp}.log'
    
    try:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)  # File gets more detailed logs
        file_handler.setFormatter(detailed_formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        logger.warning(f"Could not create file handler: {e}")
    
    return logger


def get_logger(name: str = "music_trend_analyzer") -> logging.Logger:
    """
    Get an existing logger or create a new one.
    
    Args:
        name: Logger name.
        
    Returns:
        logging.Logger: Logger instance.
    """
    return logging.getLogger(name)
