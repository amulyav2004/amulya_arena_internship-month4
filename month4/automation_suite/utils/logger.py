import logging
import os
from datetime import datetime

def setup_logger(name, log_file, level=logging.INFO):
    """Function to setup as many loggers as you want"""
    
    # Ensure logs directory exists
    log_dir = os.path.dirname(log_file)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    formatter = logging.Formatter('%(asctime)s %(levelname)s [%(name)s]: %(message)s')

    handler = logging.FileHandler(log_file)        
    handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.addHandler(handler)
    logger.addHandler(console_handler)

    return logger

# Default logger for the suite
default_log_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs', f'suite_{datetime.now().strftime("%Y%m%d")}.log')
logger = setup_logger('AutomationSuite', default_log_path)
