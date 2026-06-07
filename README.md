# AI-powered Trading Pattern Scanner

A production-oriented SaaS foundation for scanning NSE/BSE market data, detecting chart patterns, generating annotated chart screenshots, and streaming alerts through an AI-ready architecture.

## Features

- Next.js 16 App Router frontend with TypeScript, CSS modules-compatible global styling, Framer Motion, Zustand, shadcn-style UI primitives, and TradingView Lightweight Charts.
- FastAPI backend with async PostgreSQL models, Redis-ready configuration, Yahoo Finance data ingestion, WebSocket endpoint, and OpenAPI documentation.
- Rule-based scanners for Head and Shoulders, Inverse Head and Shoulders, Double/Triple Tops and Bottoms, Rounding Bottom, Flags, Pennants, Triangles, Channels, Cup and Handle, Rectangle, Wedge, and Diamond.
- Confidence scoring: shape match 40%, volume confirmation 20%, breakout confirmation 20%, trend context 10%, pattern completion 10%.
- Automatic screenshot renderer that highlights support/resistance and saves chart images.
- Docker Compose stack for web, API, PostgreSQL, and Redis.

## Quick start

```bash
docker compose up --build
```

Open http://localhost:3000 for the SaaS UI and http://localhost:8000/docs for the API.

## API

- `GET /api/scanner/live`
- `GET /api/scanner/history`
- `GET /api/patterns`
- `GET /api/patterns/{id}`
- `POST /api/watchlists`
- `POST /api/alerts`
- `GET /api/alerts`
- `GET /api/screenshots`

## Architecture

Detector functions accept normalized OHLCV data and return a consistent detection contract. The scanner engine can later load OpenCV, YOLO, CNN, or Vision Transformer adapters because API responses and persistence models are independent from the underlying detection implementation.
