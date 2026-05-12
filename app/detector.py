from ultralytics import YOLO
import cv2, numpy as np, time
from app.config import settings

_model = None

def get_model():
    global _model
    if _model is None:
        _model = YOLO(settings.MODEL_PATH)
    return _model

def detect_persons(frame_bytes: bytes) -> dict:
    start = time.time()

    # Decode JPEG bytes ke numpy array
    nparr = np.frombuffer(frame_bytes, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Resize untuk konsistensi inferensi
    frame = cv2.resize(frame, (settings.FRAME_WIDTH, settings.FRAME_HEIGHT))

    # Inference YOLOv10 (verbose=False agar tidak spam log)
    results = get_model()(frame, verbose=False)[0]

    detections = []
    for box in results.boxes:
        cls_id = int(box.cls[0])
        conf   = float(box.conf[0])

        # Filter hanya class person dan di atas threshold
        if cls_id != settings.TARGET_CLASS_ID:
            continue
        if conf < settings.CONFIDENCE_THRESHOLD:
            continue

        x1, y1, x2, y2 = map(int, box.xyxy[0])
        detections.append({
            "x1": x1, "y1": y1,
            "x2": x2, "y2": y2,
            "confidence": round(conf, 3),
        })

    return {
        "person_count" : len(detections),
        "detections"   : detections,
        "inference_ms" : int((time.time() - start) * 1000),
    }
