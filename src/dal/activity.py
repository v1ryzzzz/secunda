import uuid
from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import aliased
from starlette import status

from bll.activity import AbstractActivityStorage
from bll.schemas.activity import ActivityBase
from models.activity import Activity
from fastapi import HTTPException


class ActivityStorage(AbstractActivityStorage):

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_activities_id_by_name(self, activity_name: str):
        root_activity = await self.db.scalar(
            select(Activity).where(Activity.name == activity_name)
        )
        if not root_activity:
            return []

        recursive_cte = (
            select(Activity.id, Activity.parent_id)
            .where(Activity.id == root_activity.id)
            .cte(recursive=True)
        )

        activity_alias = aliased(Activity, name="activity_alias")
        recursive_part = (
            select(activity_alias.id, activity_alias.parent_id)
            .join(recursive_cte, activity_alias.parent_id == recursive_cte.c.id)
        )
        recursive_cte = recursive_cte.union_all(recursive_part)

        activity_ids_query = select(recursive_cte.c.id)

        activity_ids = (await self.db.execute(activity_ids_query)).scalars().all()

        return activity_ids

    async def get_all_activities_id(self) -> List[uuid.UUID]:
        query = (
            select(Activity.id)
        )
        result = await self.db.execute(query)
        activities_id = result.scalars().all()

        return activities_id
