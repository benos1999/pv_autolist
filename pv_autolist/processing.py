import logging
import threading

from pv_autolist import images

logger = logging.getLogger(__name__)

_thread: threading.Thread | None = None
_result: dict | None = None
_error: BaseException | None = None
_mode: str | None = None


def kick_off(mode):
    #Start (or restart) background processing for the given mode.
    global _thread, _result, _error, _mode

    if _thread is not None and _thread.is_alive():
        logger.info("Previous processing thread still alive; joining before restart")
        _thread.join(timeout=60)

    _result = None
    _error = None
    _mode = mode
    _thread = threading.Thread(target=run, args=(mode,), daemon=True)
    _thread.start()

def run(mode):
    global _result, _error
    try:
        _result = images.process_listing(mode)
        logger.info("Processing complete: %s", _result)
    except BaseException as exc:
        logger.exception("Processing failed")
        _error = exc

def wait_for_completion(timeout):
    
    global _thread
    if _thread is not None:
        _thread.join(timeout=timeout)
    if _error is not None:
        raise _error
    return _result if _result is not None else {"details": []}

def current_mode():
    return _mode
