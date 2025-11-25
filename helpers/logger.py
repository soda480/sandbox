import os
import sys
import logging

try:
    from colorama import init
    from colorama import Fore, Style
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False

if HAS_COLOR:
    class ColoredFormatter(logging.Formatter):
        LEVEL_COLOR = {
            logging.DEBUG:    Style.BRIGHT + Fore.CYAN,
            logging.INFO:     Style.BRIGHT + Fore.BLUE,
            logging.WARNING:  Style.BRIGHT + Fore.YELLOW,
            logging.ERROR:    Style.BRIGHT + Fore.RED,
            logging.CRITICAL: Style.BRIGHT + Fore.RED,
        }

        def __init__(self, datefmt=None):
            fmt = Style.DIM + "%(asctime)s " + Style.RESET_ALL + "%(levelname)-8s: %(message)s"
            super().__init__(fmt=fmt, datefmt=datefmt)

        def format(self, record):
            color = self.LEVEL_COLOR.get(record.levelno, Fore.WHITE)
            original_levelname = record.levelname
            record.levelname = color + original_levelname + Style.RESET_ALL
            try:
                msg = super().format(record)
            finally:
                record.levelname = original_levelname
            return msg

def setup_logging():
    root_logger = logging.getLogger()
    if getattr(root_logger, "_logging_initialized", False):
        return

    root_logger.setLevel(logging.DEBUG)
    name = os.path.splitext(os.path.basename(sys.argv[0]))[0]

    file_handler = logging.FileHandler(f"{name}.log", mode="a", encoding="utf-8")
    file_formatter = logging.Formatter(
        "%(asctime)s %(levelname)-5s [%(threadName)s] %(funcName)s: %(message)s")
    file_handler.setFormatter(file_formatter)
    file_handler.setLevel(logging.DEBUG)
    root_logger.addHandler(file_handler)

    stream_handler = logging.StreamHandler(sys.stderr)
    if HAS_COLOR:
        init(autoreset=False)
        stream_formatter = ColoredFormatter()
    else:
        stream_formatter = file_formatter

    stream_handler.setFormatter(stream_formatter)
    stream_handler.setLevel(logging.DEBUG)
    root_logger.addHandler(stream_handler)

    root_logger._logging_initialized = True

