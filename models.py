from pydantic import BaseModel
from typing import Optional

class ScanResult(BaseModel):
    emotion: str
    face_emotion: str
    audio_emotion: str
    stress_score: int
    anxiety_score: int
    image_url: Optional[str] = None
    audio_url: Optional[str] = None
    thermal_map_url: Optional[str] = None
    stress_level: Optional[str] = None
    depression_score: Optional[int] = None
    thermal_value: Optional[float] = None
    voice_energy: Optional[float] = None


    
