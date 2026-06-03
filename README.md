# Cross-Chain Bridge Monitor 🌉

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)

Real-time cross-chain bridge transaction monitor. Track transactions across major bridges with live status updates, fee comparison, and delay alerts.

## Features

- 🔍 **Multi-Bridge Monitoring** — Wormhole, Stargate, Across, deBridge, Relay
- 📊 **Real-time Dashboard** — Live WebSocket transaction feed
- 💰 **Fee Comparison** — Compare bridge fees across all monitored bridges
- ⏱️ **Delay Detection** — Alert when transactions exceed expected completion time
- 🔔 **Notifications** — Telegram/Discord alerts for stuck transactions
- 📈 **Analytics** — Bridge volume, TVL, success rates over time

## Architecture

```
┌─────────────────────────────────────────────┐
│              FastAPI Backend                 │
├──────────┬──────────┬──────────┬────────────┤
│ Wormhole │ Stargate │  Across  │  deBridge  │
│ Monitor  │ Monitor  │ Monitor  │  Monitor   │
├──────────┴──────────┴──────────┴────────────┤
│           SQLite + Analytics Engine          │
├─────────────────────────────────────────────┤
│        WebSocket → Live Dashboard UI         │
└─────────────────────────────────────────────┘
```

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/bridges` | List supported bridges |
| GET | `/api/transactions` | Recent transactions |
| GET | `/api/fees?source=X&dest=Y` | Fee comparison |
| GET | `/api/status` | Monitor health |
| WS | `/api/ws/live` | Live transaction feed |

## License

MIT
