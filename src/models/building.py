import uuid

from shapely import wkb
from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from models.base import Base
from geoalchemy2 import Geometry
from const import COORDINATE_CODE


class Building(Base):
    __tablename__ = 'building'

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    address: Mapped[str] = mapped_column(String, nullable=False)
    location: Mapped[str] = mapped_column(Geometry(geometry_type='POINT', srid=COORDINATE_CODE), nullable=False)

    organizations: Mapped[list['Organization']] = relationship(back_populates='building')

    @property
    def lat(self) -> float:
        point = wkb.loads(bytes(self.location.data))
        return point.y

    @property
    def lon(self) -> float:
        point = wkb.loads(bytes(self.location.data))
        return point.x