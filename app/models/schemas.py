from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class BridgeType(str, Enum):
    WORMHOLE = "wormhole"
    STARGATE = "stargate"
    ACROSS = "across"

class TxStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    FAILED = "failed"

class BridgeTransaction(BaseModel):
    tx_hash: str
    bridge: BridgeType
    source_chain: str
    dest_chain: str
    amount: float
    fee: float
    status: TxStatus
    timestamp: datetime

class BridgeFee(BaseModel):
    bridge: BridgeType
    source_chain: str
    dest_chain: str
    token: str
    fee_amount: float
    estimated_time: int
