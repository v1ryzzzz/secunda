import uuid
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from api.depends import verify_api_key
from bll import BLL
from bll.schemas.organization import OrganizationBase
from dal import DAL
from db import get_db

organization_router = APIRouter(prefix='/organization', tags=['organization'])


@organization_router.get(
    '/get_by_activity/',
    response_model=List[OrganizationBase]
)
async def get_organization_by_activity_name(
        activity_name: str,
        db: AsyncSession = Depends(get_db)
):
    activity_service = BLL.activity_service(DAL.activity_storage(db=db))
    activity_ids = await activity_service.get_activities_id_by_name(activity_name=activity_name)
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_organizations_by_activities_id(activity_ids=activity_ids)


@organization_router.get(
    '/get_by_name/{name}',
)
async def get_organization_by_name(
        name: str,
        db: AsyncSession = Depends(get_db),
):
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_organization_by_name(
        organization_name=name,
    )


@organization_router.get(
    '/get_by_id/{organization_id}',
)
async def get_organization_by_id(organization_id: uuid.UUID, db: AsyncSession = Depends(get_db)) -> OrganizationBase:
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_organization_by_id(
        organization_id=organization_id,
    )


@organization_router.get(
    '/get_by_building_id/{building_id}'
)
async def get_organizations_by_building_id(
        building_id: uuid.UUID,
        db: AsyncSession = Depends(get_db),
) -> List[OrganizationBase]:
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_organizations_by_building_id(
        building_id=building_id,
    )


@organization_router.get(
    '/get_by_radius/'
)
async def get_organizations_by_radius(
        lat: float,
        lon: float,
        radius: float,
        db: AsyncSession = Depends(get_db)
) -> List[OrganizationBase]:
    building_service = BLL.building_service(DAL.building_storage(db=db))
    building_ids = await building_service.get_building_ids_with_radius(lat, lon, radius)
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_organizations_by_building_ids(building_ids=building_ids)


@organization_router.get(
    '/get_by_bbox/'
)
async def get_organizations_by_radius(
        min_lat: float,
        min_lon: float,
        max_lat: float,
        max_lon: float,
        db: AsyncSession = Depends(get_db)
) -> List[OrganizationBase]:
    building_service = BLL.building_service(DAL.building_storage(db=db))
    building_ids = await building_service.get_building_ids_in_bbox(min_lat, min_lon, max_lat, max_lon)
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_organizations_by_building_ids(building_ids=building_ids)


@organization_router.get(
    '/get_all_organizations_id/'
)
async def get_all_organizations_id(db: AsyncSession = Depends(get_db)) -> List[uuid.UUID]:
    organization_service = BLL.organization_service(DAL.organization_storage(db=db))
    return await organization_service.get_all_organizations_id()

