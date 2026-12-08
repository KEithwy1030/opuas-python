"""Official Python SDK for OpuAs Quantitative Football Data API."""

from .client import OpuAsApiError, OpuAsClient

__all__ = ["OpuAsClient", "OpuAsApiError"]
__version__ = "0.1.0"
