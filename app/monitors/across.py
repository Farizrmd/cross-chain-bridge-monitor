from app.monitors.base import BaseBridgeMonitor
from app.models.schemas import BridgeTransaction, BridgeFee, BridgeType, TxStatus
from app.config import ACROSS_API

class AcrossMonitor(BaseBridgeMonitor):
    def __init__(self):
        super().__init__("Across", ACROSS_API)

    async def fetch_transactions(self, since):
        try:
            resp = await self.client.get(f"{self.api_url}/fills", params={"since": since})
            if resp.status_code == 200:
                return resp.json()
        except Exception:
            self.error_count += 1
        return []

    async def fetch_fees(self, src, dst, token):
        return BridgeFee(bridge=BridgeType.ACROSS, source_chain=src, dest_chain=dst,
                        token=token, fee_amount=0.0, estimated_time=300)
