import uuid
from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from bll import BLL
from dal import DAL
from db import get_db

activity_router = APIRouter(prefix='/activity', tags=['activity'])


@activity_router.get(
    '/get_all_organizations_id/'
)
async def get_all_organizations_id(db: AsyncSession = Depends(get_db)) -> List[uuid.UUID]:
    activity_service = BLL.activity_service(DAL.activity_storage(db=db))
    return await activity_service.get_all_activities_id()
