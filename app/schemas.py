from pydantic import BaseModel
from typing import List

class Detection(BaseModel):
    x1: int
    y1: int
    x2: int
    y2: int
    confidence: float

class DetectionResponse(BaseModel):
    person_count: int
    detections: List[Detection]
    inference_ms: int

class StatsResponse(BaseModel):
    total_detections: int
    avg_person_count: float
