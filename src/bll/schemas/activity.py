import uuid
from pydantic import BaseModel, ConfigDict
from typing import Optional


class ActivityBase(BaseModel):
    id: uuid.UUID
    name: str
    parent_id: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)
