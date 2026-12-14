"""opstool — 4장 전체에서 함께 쓰는 운영 자동화 공용 패키지."""
__version__ = "0.1.0"
from .config import SETTINGS, describe
__all__ = ["SETTINGS", "describe", "__version__"]
