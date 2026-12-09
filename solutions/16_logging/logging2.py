import logging

logger = logging.getLogger(__name__)


def process(items):
    logger.info("processing %s", items)
    return len(items)
