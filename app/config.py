from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DB_HOST: str
    DB_PORT: int = 3306
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str
    # YOLO
    MODEL_PATH: str = "weights/yolov10n.pt"
    CONFIDENCE_THRESHOLD: float = 0.45
    TARGET_CLASS_ID: int = 0  # 0 = person di COCO dataset
    # App
    APP_PORT: int = 8000
    MAX_FPS: int = 10
    FRAME_WIDTH: int = 640
    FRAME_HEIGHT: int = 480
    # CORS
    ALLOWED_ORIGINS: str = "http://localhost:3000"

    class Config:
        env_file = ".env"

settings = Settings()
