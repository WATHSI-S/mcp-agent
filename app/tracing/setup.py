"""LangFuse tracing setup. Conditionally enables @observe() decorator."""

import logging

from app.config import settings

logger = logging.getLogger(__name__)


def get_observe():
    """Return @observe decorator if LangFuse configured, else no-op passthrough."""
    if not settings.langfuse_public_key or not settings.langfuse_secret_key:
        def _noop(name=None, as_type=None):
            def _wrapper(fn):
                return fn
            return _wrapper
        return _noop

    try:
        from langfuse.decorators import observe
        return observe
    except ImportError:
        logger.warning("langfuse package not installed — tracing disabled")
        def _noop(name=None, as_type=None):
            def _wrapper(fn):
                return fn
            return _wrapper
        return _noop
