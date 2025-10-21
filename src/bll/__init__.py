from bll.activity import ActivityService
from bll.building import BuildingService
from bll.organization import OrganizationService


class BLL:
    activity_service = ActivityService
    organization_service = OrganizationService
    building_service = BuildingService
