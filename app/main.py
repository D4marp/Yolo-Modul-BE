from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from app import detector, models, schemas
from app.database import engine, get_db
from app.config import settings
import json

# Buat tabel otomatis saat startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="YOLO Human Detector API", version="1.0.0")

origins = settings.ALLOWED_ORIGINS.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws/detect")
async def ws_detect(
    websocket: WebSocket,
    source: str = "web",
    db: Session = Depends(get_db)
):
    await websocket.accept()
    try:
        while True:
            # Terima frame sebagai bytes (JPEG)
            frame_bytes = await websocket.receive_bytes()
            result      = detector.detect_persons(frame_bytes)

            # Hitung rata-rata confidence
            avg_conf = (
                sum(d["confidence"] for d in result["detections"])
                / len(result["detections"])
                if result["detections"] else 0.0
            )

            # Simpan log ke MySQL
            log = models.DetectionLog(
                source       = source,
                person_count = result["person_count"],
                confidence   = round(avg_conf, 3),
                frame_width  = settings.FRAME_WIDTH,
                frame_height = settings.FRAME_HEIGHT,
            )
            db.add(log)
            db.commit()

            # Kirim hasil ke client sebagai JSON
            await websocket.send_text(json.dumps(result))

    except WebSocketDisconnect:
        pass

@app.get("/health")
def health():
    return {
        "status": "ok",
        "model" : "yolov10n",
        "device": "cpu",
    }

@app.get("/stats", response_model=schemas.StatsResponse)
def stats(db: Session = Depends(get_db)):
    total = db.query(func.count(models.DetectionLog.id)).scalar() or 0
    avg   = db.query(func.avg(models.DetectionLog.person_count)).scalar() or 0.0
    return schemas.StatsResponse(
        total_detections=total,
        avg_person_count=round(float(avg), 2),
    )
