import asyncio
import logging
from datetime import datetime, timedelta
from app.monitors.wormhole import WormholeMonitor
from app.monitors.stargate import StargateMonitor
from app.monitors.across import AcrossMonitor
from app.config import POLL_INTERVAL

logger = logging.getLogger(__name__)

class BridgeMonitorManager:
    def __init__(self):
        self.monitors = {"wormhole": WormholeMonitor(), "stargate": StargateMonitor(), "across": AcrossMonitor()}
        self.recent_transactions = []

    async def start_all(self):
        tasks = [self._poll(name, m) for name, m in self.monitors.items()]
        await asyncio.gather(*tasks)

    async def _poll(self, name, monitor):
        while True:
            try:
                since = int((datetime.utcnow() - timedelta(hours=1)).timestamp())
                txs = await monitor.fetch_transactions(since)
                if txs:
                    self.recent_transactions.extend(txs)
                    self.recent_transactions = self.recent_transactions[-1000:]
                monitor.is_running = True
            except Exception as e:
                logger.error(f"[{name}] {e}")
                monitor.is_running = False
            await asyncio.sleep(POLL_INTERVAL)

    def get_status(self):
        return {n: m.get_status() for n, m in self.monitors.items()}

    def get_recent(self, limit=50):
        return self.recent_transactions[-limit:]
