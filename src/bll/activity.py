import abc
import uuid
from typing import List

from bll.schemas.activity import ActivityBase


class AbstractActivityStorage(abc.ABC):

    @abc.abstractmethod
    async def get_activities_id_by_name(self, activity_name: str):
        ...

    @abc.abstractmethod
    async def get_all_activities_id(self) -> List[uuid.UUID]:
        ...


class ActivityService:

    def __init__(self, storage: AbstractActivityStorage):
        self.storage = storage

    async def get_activities_id_by_name(self, activity_name: str):
        return await self.storage.get_activities_id_by_name(activity_name=activity_name)

    async def get_all_activities_id(self):
        return await self.storage.get_all_activities_id()
