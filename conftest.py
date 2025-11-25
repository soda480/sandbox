import re
import sys
import pytest
import logging
from colorama import Fore
from helpers.logger import setup_logging

logger = logging.getLogger(__name__)

# global variable set once per pytest session
PYTEST_CONFIG = None

def pytest_addoption(parser):
    parser.addoption(
        '--log',
        dest='log',
        action='store_true',
        help='log messages to stdout and logfile')

@pytest.fixture(scope='session', autouse=True)
def setup(request):
    if request.config.getoption('--log'):
        highlights = [
            (re.compile(r'\brunning\b'), Fore.CYAN),
            (re.compile(r'\bcompleted\b'), Fore.CYAN),
        ]
        setup_logging(highlights=highlights)

@pytest.fixture(scope='module')
def shared_state(request):
    shared_state = {
        'key1': 'value1',
        'key2': 'value2',
        'key3': 'value3'
    }
    return shared_state

def pytest_sessionstart(session):
    # store config globally for use inside hooks
    global PYTEST_CONFIG
    PYTEST_CONFIG = session.config

def pytest_runtest_logstart(nodeid, location):
    global PYTEST_CONFIG

    if PYTEST_CONFIG is None:
        return

    # require both --log and -s
    if PYTEST_CONFIG.getoption('--log') and PYTEST_CONFIG.getoption('capture') == 'no':
        sys.stdout.write('\n')
        sys.stdout.flush()