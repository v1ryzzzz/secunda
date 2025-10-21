import abc
import uuid
from typing import List

from bll.schemas.organization import OrganizationBase


class AbstractOrganizationStorage(abc.ABC):

    @abc.abstractmethod
    async def get_organization_by_id(self, organization_id: uuid.UUID) -> OrganizationBase:
        ...

    @abc.abstractmethod
    async def get_organization_by_name(self, organization_name: str) -> OrganizationBase:
        ...

    @abc.abstractmethod
    async def get_organizations_by_activities_id(self, activity_ids: List[uuid.UUID]) -> List[OrganizationBase]:
        ...

    @abc.abstractmethod
    async def get_organizations_by_building_id(self, building_id: uuid.UUID) -> List[OrganizationBase]:
        ...

    @abc.abstractmethod
    async def get_organizations_by_building_ids(self, building_ids: List[uuid.UUID]) -> List[OrganizationBase]:
        ...

    @abc.abstractmethod
    async def get_all_organizations_id(self) -> List[uuid.UUID]:
        ...


class OrganizationService:

    def __init__(self, storage: AbstractOrganizationStorage):
        self.storage = storage

    async def get_organization_by_id(self, organization_id: int) -> OrganizationBase:
        return await self.storage.get_organization_by_id(organization_id=organization_id)

    async def get_organization_by_name(self, organization_name: str) -> OrganizationBase:
        return await self.storage.get_organization_by_name(organization_name=organization_name)

    async def get_organizations_by_activities_id(self, activity_ids: List[uuid.UUID]) -> list[OrganizationBase]:
        return await self.storage.get_organizations_by_activities_id(activity_ids=activity_ids)

    async def get_organizations_by_building_id(self, building_id: uuid.UUID) -> List[OrganizationBase]:
        return await self.storage.get_organizations_by_building_id(building_id=building_id)

    async def get_organizations_by_building_ids(self, building_ids: List[uuid.UUID]) -> List[OrganizationBase]:
        return await self.storage.get_organizations_by_building_ids(building_ids=building_ids)

    async def get_all_organizations_id(self) -> List[uuid.UUID]:
        return await self.storage.get_all_organizations_id()
