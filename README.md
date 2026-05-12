# YOLO Human Detector — Backend

## Cara Menjalankan

1. Salin env:
   ```bash
   cp .env.example .env
   ```

2. Jalankan dengan Docker:
   ```bash
   docker compose up -d --build
   ```

3. Cek status:
   ```
   GET http://localhost:8000/health
   ```

4. WebSocket endpoint:
   ```
   ws://localhost:8000/ws/detect?source=web
   ws://localhost:8000/ws/detect?source=mobile
   ```

## Endpoint

| Method | Path       | Deskripsi                    |
|--------|------------|------------------------------|
| WS     | /ws/detect | Stream frame → hasil deteksi |
| GET    | /health    | Status backend + model       |
| GET    | /stats     | Statistik total deteksi      |

## Format WebSocket

Kirim (client → backend): bytes JPEG frame

Terima (backend → client):
```json
{
  "person_count": 2,
  "detections": [
    { "x1": 100, "y1": 50, "x2": 280, "y2": 420, "confidence": 0.91 }
  ],
  "inference_ms": 38
}
```
