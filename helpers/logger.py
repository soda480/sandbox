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
        LEVEL_COLORS = {
            logging.DEBUG:    Style.BRIGHT + Fore.CYAN,
            logging.INFO:     Style.BRIGHT + Fore.BLUE,
            logging.WARNING:  Style.BRIGHT + Fore.YELLOW,
            logging.ERROR:    Style.BRIGHT + Fore.RED,
            logging.CRITICAL: Style.BRIGHT + Fore.RED,
        }

        def __init__(self, *args, **kwargs):
            self.highlights = kwargs.pop('highlights', []) or []
            super().__init__(*args, **kwargs)

        def _apply_highlights(self, message):
            out = message
            for pattern, color in self.highlights:
                def replace(m):
                    text = m.group(0)
                    return f'{color}{text}{Style.RESET_ALL}{Fore.WHITE}'
                out = pattern.sub(replace, out)
            return out

        def format(self, record):
            timestamp = self.formatTime(record, self.datefmt)
            level_color = self.LEVEL_COLORS.get(record.levelno, Fore.WHITE)

            raw_msg = record.getMessage()
            colored_msg = self._apply_highlights(raw_msg)

            thread_name = record.threadName
            if thread_name == 'MainThread':
                thread_name = 'thread_M'

            msg = (
                f"{Style.DIM}{timestamp}{Style.RESET_ALL} "
                f"{level_color}{record.levelname:<5}{Style.RESET_ALL} "
                f"[{thread_name}] "
                f"{Fore.WHITE}{record.funcName}: {colored_msg}{Style.RESET_ALL}"
            )

            if record.exc_info:
                msg += '\n' + self.formatException(record.exc_info)

            return msg

def setup_logging(name=None, highlights=None):
    root_logger = logging.getLogger()
    if getattr(root_logger, '_logging_initialized', False):
        return

    root_logger.setLevel(logging.DEBUG)
    if name is None:
        name = os.path.splitext(os.path.basename(sys.argv[0]))[0]

    file_handler = logging.FileHandler(f'{name}.log', mode='a', encoding='utf-8')
    file_formatter = logging.Formatter(
        '%(asctime)s %(levelname)-5s [%(threadName)s] %(funcName)s: %(message)s')
    file_handler.setFormatter(file_formatter)
    file_handler.setLevel(logging.DEBUG)
    root_logger.addHandler(file_handler)

    stream_handler = logging.StreamHandler(sys.stderr)
    if HAS_COLOR:
        init(autoreset=False)
        stream_formatter = ColoredFormatter(highlights=highlights)
    else:
        stream_formatter = file_formatter

    stream_handler.setFormatter(stream_formatter)
    stream_handler.setLevel(logging.DEBUG)
    root_logger.addHandler(stream_handler)

    root_logger._logging_initialized = True

