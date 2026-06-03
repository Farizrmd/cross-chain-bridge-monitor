import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes import router
from app.models.database import init_db
from app.monitors.manager import BridgeMonitorManager

monitor_manager = BridgeMonitorManager()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    task = asyncio.create_task(monitor_manager.start_all())
    yield
    task.cancel()

app = FastAPI(title="Bridge Monitor", version="1.0.0", lifespan=lifespan)
app.include_router(router, prefix="/api")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return {"status": "running", "bridges": ["wormhole", "stargate", "across"]}

@app.get("/health")
async def health():
    return {"status": "healthy", "monitors": monitor_manager.get_status()}
