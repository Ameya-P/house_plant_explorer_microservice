from pydantic import BaseModel
from typing import Optional
from enums import Light, Water, Category

class Plant(BaseModel):
    common_name: str
    botanical_name: str
    light_needs: Light
    watering_frequency: Water
    description: str
    category: Category
    image_id: str

class PlantRequest(BaseModel):
    category: Optional[str] = None
    size: Optional[int] = 20
    
class PlantResponse(BaseModel):
    plants: list[Plant]