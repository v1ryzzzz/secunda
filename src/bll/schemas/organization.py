import uuid
from pydantic import BaseModel, ConfigDict
from typing import List
from bll.schemas.activity import ActivityBase
from bll.schemas.building import BuildingBase
from bll.schemas.utility import PhoneBase


class OrganizationBase(BaseModel):
    id: uuid.UUID
    name: str
    phones: List[PhoneBase]
    building: BuildingBase
    activities: List[ActivityBase]

    model_config = ConfigDict(from_attributes=True)
