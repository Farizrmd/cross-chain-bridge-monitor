from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Optional

router = APIRouter()
clients = []

@router.get("/bridges")
async def list_bridges():
    return [{"name": "wormhole"}, {"name": "stargate"}, {"name": "across"}]

@router.get("/transactions")
async def get_transactions(limit: int = 50):
    from app.main import monitor_manager
    return monitor_manager.get_recent(limit)

@router.get("/fees")
async def get_fees(source: str, dest: str, token: str = "USDC"):
    from app.main import monitor_manager
    return [await m.fetch_fees(source, dest, token) for m in monitor_manager.monitors.values()]

@router.get("/status")
async def get_status():
    from app.main import monitor_manager
    return monitor_manager.get_status()

@router.websocket("/ws/live")
async def ws_live(ws: WebSocket):
    await ws.accept()
    clients.append(ws)
    try:
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        clients.remove(ws)
