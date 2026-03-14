import logging

from lex_kitch.core.config import settings


def _build_logger() -> logging.Logger:
    logger = logging.getLogger(settings.project_name)
    logger.setLevel(logging.INFO)
    if logger.handlers:
        return logger

    handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    )
    logger.addHandler(handler)
    return logger


logger = _build_logger()
