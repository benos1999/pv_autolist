"""Background-thread orchestrator for images.process_listing.

Used by GUI panels so the BiRefNet inference (slow first-call download +
per-image inference) runs while the user is typing the title. ExtractorPanel
calls kick_off() on entry; the relevant DetailsPanel calls
wait_for_completion() on entry.

Module-level state — only one listing in flight at a time, which matches the
single-track Simplebook flow.
"""

import logging
import threading

from pv_autolist import images

logger = logging.getLogger(__name__)

_thread: threading.Thread | None = None
_result: dict | None = None
_error: BaseException | None = None
_mode: str | None = None


def kick_off(mode: str) -> None:
    """Start (or restart) background processing for the given mode."""
    global _thread, _result, _error, _mode

    if _thread is not None and _thread.is_alive():
        logger.info("Previous processing thread still alive; joining before restart")
        _thread.join(timeout=60)

    _result = None
    _error = None
    _mode = mode
    _thread = threading.Thread(target=_run, args=(mode,), daemon=True)
    _thread.start()


def _run(mode: str) -> None:
    global _result, _error
    try:
        _result = images.process_listing(mode)
        logger.info("Processing complete: %s", _result)
    except BaseException as exc:
        logger.exception("Processing failed")
        _error = exc


def wait_for_completion(timeout: float | None = None) -> dict:
    """Block until the in-flight processing finishes; return its result.

    Raises whatever exception the worker raised (if any). Returns an empty
    result dict if kick_off was never called.
    """
    global _thread
    if _thread is not None:
        _thread.join(timeout=timeout)
    if _error is not None:
        raise _error
    return _result if _result is not None else {"details": []}


def current_mode() -> str | None:
    return _mode
