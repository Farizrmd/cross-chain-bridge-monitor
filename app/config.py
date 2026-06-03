import os
from dotenv import load_dotenv

load_dotenv()

WORMHOLE_RPC = os.getenv("WORMHOLE_RPC", "https://wormhole-v2-mainnet-api.certus.one")
STARGATE_API = os.getenv("STARGATE_API", "https://api.stargate.finance")
ACROSS_API = os.getenv("ACROSS_API", "https://across.to/api")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./bridge_monitor.db")
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
POLL_INTERVAL = int(os.getenv("POLL_INTERVAL", "30"))
