from api.activity import activity_router
from api.building import building_router
from api.organization import organization_router


class API:
    activity_router = activity_router
    building_router = building_router
    organization_router = organization_router
