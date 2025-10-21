from fastapi import APIRouter, Depends

from api import API
from api.depends import verify_api_key

router = APIRouter(prefix='/api')


@router.get(
    '/test_api_key/'
)
async def test_api_key(
        api_key: str = Depends(verify_api_key)
):
    return True


router.include_router(API.activity_router)
router.include_router(API.organization_router)
router.include_router(API.building_router)
