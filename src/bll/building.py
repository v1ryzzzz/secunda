import abc
import uuid
from typing import List


class AbstractBuildingStorage(abc.ABC):
    @abc.abstractmethod
    async def get_building_ids_with_radius(self, lat: float, lon: float, radius: float) -> list[uuid.UUID]:
        ...

    @abc.abstractmethod
    async def get_building_ids_in_bbox(
            self,
            min_lat: float,
            min_lon: float,
            max_lat: float,
            max_lon: float
    ) -> List[uuid.UUID]:
        ...

    @abc.abstractmethod
    async def get_all_buildings_id(self) -> List[uuid.UUID]:
        ...


class BuildingService:
    def __init__(self, storage: AbstractBuildingStorage):
        self.storage = storage

    async def get_building_ids_with_radius(self, lat: float, lon: float, radius: float) -> list[uuid.UUID]:
        return await self.storage.get_building_ids_with_radius(lat, lon, radius)

    async def get_building_ids_in_bbox(
            self,
            min_lat: float,
            min_lon: float,
            max_lat: float,
            max_lon: float
    ) -> List[uuid.UUID]:
        return await self.storage.get_building_ids_in_bbox(min_lat, min_lon, max_lat, max_lon)

    async def get_all_buildings_id(self) -> List[uuid.UUID]:
        return await self.storage.get_all_buildings_id()
