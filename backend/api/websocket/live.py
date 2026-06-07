from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()
connections: set[WebSocket] = set()


@router.websocket("/ws/scanner")
async def scanner_socket(websocket: WebSocket):
    await websocket.accept()
    connections.add(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        connections.discard(websocket)


async def broadcast_detection(payload: dict):
    for websocket in list(connections):
        await websocket.send_json(payload)
