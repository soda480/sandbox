import random
import time
import logging

logger = logging.getLogger(__name__)

def runit(name):
    sleep = random.uniform(.5, 10.5)
    logger.debug(f'{name} running - sleeping {sleep:.2f}s')
    time.sleep(sleep)
    logger.info(f'{name} completed')