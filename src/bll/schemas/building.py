import uuid
from pydantic import BaseModel, ConfigDict


class BuildingBase(BaseModel):
    id: uuid.UUID
    address: str
    lat: float
    lon: float

    model_config = ConfigDict(from_attributes=True)
