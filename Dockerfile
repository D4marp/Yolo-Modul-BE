FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl \
    libgl1 \
    libglib2.0-0 \
    libsm6 libxext6 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir \
    torch==2.3.0+cpu \
    torchvision==0.18.0+cpu \
    torchaudio==2.3.0+cpu \
    -f https://download.pytorch.org/whl/torch_stable.html
RUN pip install --no-cache-dir -r requirements.txt

COPY weights/ /app/weights/

# Download model YOLOv10n saat build jika belum ada
RUN test -f /app/weights/yolov10n.pt || (\
        mkdir -p /app/weights && \
        curl -L "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov10n.pt" \
            -o /app/weights/yolov10n.pt)

COPY app/ ./app/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
