import logging
import os


def get_logger():

    log_folder = "reports/logs"
    os.makedirs(
        log_folder,
        exist_ok=True
    )

    logger = logging.getLogger()

    if logger.hasHandlers():
        return logger

    logger.setLevel(
        logging.INFO
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler = logging.FileHandler(
        "reports/logs/test.log"
    )

    file_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        file_handler
    )

    return logger
