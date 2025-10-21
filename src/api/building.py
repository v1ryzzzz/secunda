import uuid
from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from bll import BLL
from dal import DAL
from db import get_db

building_router = APIRouter(prefix='/building', tags=['building'])


@building_router.get(
    '/get_all_buildings_id/'
)
async def get_all_buildings_id(db: AsyncSession = Depends(get_db)) -> List[uuid.UUID]:
    building_service = BLL.building_service(DAL.building_storage(db=db))
    return await building_service.get_all_buildings_id()
