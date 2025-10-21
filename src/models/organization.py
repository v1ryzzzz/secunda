import uuid
from sqlalchemy import ForeignKey, String, Table, Column
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from models.base import Base

organization_activity = Table(
    'organization_activity',
    Base.metadata,
    Column('organization_id', UUID(as_uuid=True), ForeignKey('organization.id'), primary_key=True),
    Column('activity_id', UUID(as_uuid=True), ForeignKey('activity.id'), primary_key=True),
)


class Organization(Base):
    __tablename__ = 'organization'

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String, nullable=False)
    building_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey('building.id'))

    building: Mapped['Building'] = relationship(back_populates='organizations')
    phones: Mapped[list['Phone']] = relationship(back_populates='organization', cascade='all, delete')
    activities: Mapped[list['Activity']] = relationship(secondary=organization_activity, backref='organizations')
