import uuid
from typing import List, Union

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from bll.organization import AbstractOrganizationStorage
from bll.schemas.organization import OrganizationBase
from models.organization import Organization, organization_activity


class OrganizationStorage(AbstractOrganizationStorage):

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_organization_by_id(self, organization_id: int) -> OrganizationBase:
        query = (
            select(Organization)
            .options(
                selectinload(Organization.phones),
                selectinload(Organization.building),
                selectinload(Organization.activities),
            )
            .where(Organization.id == organization_id)
        )
        query_result = await self.db.execute(query)
        organization = query_result.scalar()
        return OrganizationBase.from_orm(organization)

    async def get_organization_by_name(
            self,
            organization_name: str
    ) -> Union[List[OrganizationBase], OrganizationBase]:
        query = (
            select(Organization)
            .options(
                selectinload(Organization.phones),
                selectinload(Organization.building),
                selectinload(Organization.activities),
            )
            .where(func.similarity(Organization.name, organization_name) > 0.1)
            .order_by(func.similarity(Organization.name, organization_name).desc())
            .limit(20)
        )
        query_result = await self.db.execute(query)
        organizations = query_result.scalars().all()

        if not organizations:
            return []

        if len(organizations) == 1:
            return OrganizationBase.from_orm(organizations[0])

        return [OrganizationBase.from_orm(org) for org in organizations]

    async def get_organizations_by_activities_id(self, activity_ids: List[uuid.UUID]) -> list[OrganizationBase]:

        if not activity_ids:
            return []

        query = (
            select(Organization)
            .options(
                selectinload(Organization.building),
                selectinload(Organization.phones),
                selectinload(Organization.activities)
            )
            .join(organization_activity)
            .where(organization_activity.c.activity_id.in_(activity_ids))
            .distinct()
        )
        result = await self.db.execute(query)
        organizations = result.scalars().all()

        return [OrganizationBase.from_orm(org) for org in organizations]

    async def get_organizations_by_building_id(self, building_id: uuid.UUID) -> List[OrganizationBase]:
        query = (
            select(Organization)
            .where(Organization.building_id == building_id)
            .options(
                selectinload(Organization.building),
                selectinload(Organization.phones),
                selectinload(Organization.activities)
            )
        )
        result = await self.db.execute(query)
        organizations = result.scalars().all()

        return [OrganizationBase.from_orm(org) for org in organizations]

    async def get_organizations_by_building_ids(self, building_ids: List[uuid.UUID]) -> List[OrganizationBase]:
        query = (
            select(Organization)
            .where(Organization.building_id.in_(building_ids))
            .options(
                selectinload(Organization.building),
                selectinload(Organization.phones),
                selectinload(Organization.activities)
            )
        )
        result = await self.db.execute(query)
        organizations = result.scalars().all()

        return [OrganizationBase.from_orm(org) for org in organizations]

    async def get_all_organizations_id(self) -> List[uuid.UUID]:
        query = (
            select(Organization.id)
        )
        result = await self.db.execute(query)
        organizations_id = result.scalars().all()

        return organizations_id
