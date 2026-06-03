import httpx
import logging
from abc import ABC, abstractmethod
from typing import List
from app.models.schemas import BridgeTransaction, BridgeFee

logger = logging.getLogger(__name__)

class BaseBridgeMonitor(ABC):
    def __init__(self, name: str, api_url: str):
        self.name = name
        self.api_url = api_url
        self.client = httpx.AsyncClient(timeout=30)
        self.is_running = False
        self.error_count = 0

    @abstractmethod
    async def fetch_transactions(self, since: int) -> List[BridgeTransaction]:
        pass

    @abstractmethod
    async def fetch_fees(self, src: str, dst: str, token: str) -> BridgeFee:
        pass

    def get_status(self) -> dict:
        return {"name": self.name, "running": self.is_running, "errors": self.error_count}
