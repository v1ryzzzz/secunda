import uuid
from pydantic import BaseModel, ConfigDict


class PhoneBase(BaseModel):
    id: uuid.UUID
    number: str

    model_config = ConfigDict(from_attributes=True)
