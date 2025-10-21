"""create test data

Revision ID: e5bcfa97a4e7
Revises: 20cb34639b23
Create Date: 2025-06-02 15:54:02.760825

"""
from typing import Sequence, Union
from alembic import op
import uuid
from sqlalchemy.sql import text

# revision identifiers, used by Alembic.
revision: str = 'e5bcfa97a4e7'
down_revision: Union[str, None] = '20cb34639b23'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    bind = op.get_bind()

    has_activities = bind.execute(text("SELECT COUNT(*) FROM activity")).scalar() > 0
    has_buildings = bind.execute(text("SELECT COUNT(*) FROM building")).scalar() > 0
    has_organizations = bind.execute(text("SELECT COUNT(*) FROM organization")).scalar() > 0

    if not has_activities:
        activities = [
            {'id': uuid.uuid4(), 'name': 'Еда', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Мясная продукция', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Молочная продукция', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Колбасы', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Сосиски', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Варёные колбасы', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Копчёные колбасы', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Автомобили', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Грузовые', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Легковые', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Запчасти', 'parent_id': None},
            {'id': uuid.uuid4(), 'name': 'Аксессуары', 'parent_id': None},
        ]

        activities[1]['parent_id'] = activities[0]['id']
        activities[2]['parent_id'] = activities[0]['id']

        activities[3]['parent_id'] = activities[1]['id']
        activities[4]['parent_id'] = activities[1]['id']

        activities[5]['parent_id'] = activities[3]['id']
        activities[6]['parent_id'] = activities[3]['id']

        activities[8]['parent_id'] = activities[7]['id']
        activities[9]['parent_id'] = activities[7]['id']

        activities[10]['parent_id'] = activities[9]['id']
        activities[11]['parent_id'] = activities[9]['id']

        for activity in activities:
            op.execute(
                text("INSERT INTO activity (id, name, parent_id) VALUES (:id, :name, :parent_id)").bindparams(
                    id=activity['id'],
                    name=activity['name'],
                    parent_id=activity['parent_id']
                )
            )

    if not has_buildings:
        buildings = [
            {'id': uuid.uuid4(), 'address': 'г. Москва, ул. Ленина 1, офис 3',
             'location': 'POINT(37.617494 55.755826)'},
            {'id': uuid.uuid4(), 'address': 'г. Москва, ул. Блюхера 32/1', 'location': 'POINT(37.583333 55.75)'},
            {'id': uuid.uuid4(), 'address': 'г. Санкт-Петербург, Невский пр. 28',
             'location': 'POINT(30.335099 59.934280)'},
            {'id': uuid.uuid4(), 'address': 'г. Екатеринбург, ул. Малышева 51',
             'location': 'POINT(60.597465 56.838011)'},
            {'id': uuid.uuid4(), 'address': 'г. Новосибирск, ул. Ленина 12',
             'location': 'POINT(82.920430 55.030199)'},
        ]

        for building in buildings:
            op.execute(
                text(
                    "INSERT INTO building (id, address, location) VALUES (:id, :address, ST_GeomFromText(:location, 4326))").bindparams(
                    id=building['id'],
                    address=building['address'],
                    location=building['location']
                )
            )

    if not has_organizations:
        building_ids = [row[0] for row in bind.execute(text("SELECT id FROM building")).fetchall()]
        activity_ids = [row[0] for row in bind.execute(text("SELECT id FROM activity")).fetchall()]

        if building_ids and activity_ids:
            organizations = [
                {'id': uuid.uuid4(), 'name': 'ООО "Рога и Копыта"', 'building_id': building_ids[0]},
                {'id': uuid.uuid4(), 'name': 'ЗАО "Молочные продукты"', 'building_id': building_ids[1]},
                {'id': uuid.uuid4(), 'name': 'ИП Иванов', 'building_id': building_ids[2]},
                {'id': uuid.uuid4(), 'name': 'ООО "Автозапчасти"', 'building_id': building_ids[3]},
                {'id': uuid.uuid4(), 'name': 'АО "Мясопром"', 'building_id': building_ids[4]},
            ]

            for org in organizations:
                op.execute(
                    text(
                        "INSERT INTO organization (id, name, building_id) VALUES (:id, :name, :building_id)").bindparams(
                        id=org['id'],
                        name=org['name'],
                        building_id=org['building_id']
                    )
                )

            phones = [
                {'id': uuid.uuid4(), 'number': '2-222-222', 'organization_id': organizations[0]['id']},
                {'id': uuid.uuid4(), 'number': '3-333-333', 'organization_id': organizations[0]['id']},
                {'id': uuid.uuid4(), 'number': '8-923-666-13-13', 'organization_id': organizations[0]['id']},
                {'id': uuid.uuid4(), 'number': '555-55-55', 'organization_id': organizations[1]['id']},
                {'id': uuid.uuid4(), 'number': '777-77-77', 'organization_id': organizations[2]['id']},
                {'id': uuid.uuid4(), 'number': '999-99-99', 'organization_id': organizations[3]['id']},
                {'id': uuid.uuid4(), 'number': '111-11-11', 'organization_id': organizations[4]['id']},
            ]

            for phone in phones:
                op.execute(
                    text(
                        "INSERT INTO phone (id, number, organization_id) VALUES (:id, :number, :organization_id)").bindparams(
                        id=phone['id'],
                        number=phone['number'],
                        organization_id=phone['organization_id']
                    )
                )

            org_activities = [
                {'organization_id': organizations[0]['id'], 'activity_id': activity_ids[7]},
                {'organization_id': organizations[1]['id'], 'activity_id': activity_ids[2]},
                {'organization_id': organizations[2]['id'], 'activity_id': activity_ids[1]},
                {'organization_id': organizations[2]['id'], 'activity_id': activity_ids[2]},
                {'organization_id': organizations[3]['id'], 'activity_id': activity_ids[10]},
                {'organization_id': organizations[3]['id'], 'activity_id': activity_ids[11]},
                {'organization_id': organizations[4]['id'], 'activity_id': activity_ids[3]},
            ]

            for org_act in org_activities:
                op.execute(
                    text(
                        "INSERT INTO organization_activity (organization_id, activity_id) VALUES (:org_id, :act_id)").bindparams(
                        org_id=org_act['organization_id'],
                        act_id=org_act['activity_id']
                    )
                )


def downgrade():
    pass
