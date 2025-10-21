import uuid
from typing import List

from geoalchemy2.functions import ST_DWithin, ST_Transform
from geoalchemy2.shape import from_shape
from shapely.geometry import box
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from bll.building import AbstractBuildingStorage
from const import COORDINATE_CODE, METERS_CODE
from models import Building


class BuildingStorage(AbstractBuildingStorage):

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_building_ids_in_bbox(
            self,
            min_lat: float,
            min_lon: float,
            max_lat: float,
            max_lon: float
    ) -> List[uuid.UUID]:
        envelope = from_shape(box(min_lon, min_lat, max_lon, max_lat), srid=COORDINATE_CODE)

        query = select(Building.id).where(
            func.ST_Within(Building.location, envelope)
        )

        result = await self.db.execute(query)
        building_ids = [row[0] for row in result.all()]
        return building_ids

    async def get_building_ids_with_radius(self, lat: float, lon: float, radius: float) -> list[uuid.UUID]:
        point_wkt = f'POINT({lon} {lat})'

        query = select(Building.id).where(
            ST_DWithin(
                ST_Transform(Building.location, METERS_CODE),
                ST_Transform(func.ST_GeomFromText(point_wkt, COORDINATE_CODE), METERS_CODE),
                radius
            )
        )

        result = await self.db.execute(query)
        building_ids = [row[0] for row in result.all()]
        return building_ids

    async def get_all_buildings_id(self) -> List[uuid.UUID]:
        query = (
            select(Building.id)
        )
        result = await self.db.execute(query)
        buildings_id = result.scalars().all()

        return buildings_id
