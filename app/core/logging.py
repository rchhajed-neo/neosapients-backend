import logging
import sys
from typing import Optional
from app.core.config import settings

def setup_logging(name: Optional[str] = None) -> logging.Logger:
    """Setup logging configuration"""
    
    # Create logger
    logger = logging.getLogger(name or __name__)
    
    # Set log level
    logger.setLevel(getattr(logging, settings.LOG_LEVEL.upper()))
    
    # Create console handler if not already exists
    if not logger.handlers:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(getattr(logging, settings.LOG_LEVEL.upper()))
        
        # Create formatter
        formatter = logging.Formatter(settings.LOG_FORMAT)
        console_handler.setFormatter(formatter)
        
        # Add handler to logger
        logger.addHandler(console_handler)
    
    return logger

# Create default logger
logger = setup_logging("neosapients")
