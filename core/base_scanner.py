import logging
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)

class BaseScanner(ABC):
    """Abstract base class for all cloud service scanners."""
    def __init__(self, config=None):
        self.config = config or {}
        logger.debug(f"Initializing {self.__class__.__name__} with config: {config}")
    
    @abstractmethod
    def scan(self, config=None) -> dict:
        """Perform security scan on the given configuration."""
        pass
    
    @abstractmethod
    def get_mitre_mapping(self) -> dict:
        """Return MITRE ATT&CK mapping for this scanner."""
        pass
