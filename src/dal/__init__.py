from dal.activity import ActivityStorage
from dal.building import BuildingStorage
from dal.organization import OrganizationStorage


class DAL:
    activity_storage = ActivityStorage
    organization_storage = OrganizationStorage
    building_storage = BuildingStorage
