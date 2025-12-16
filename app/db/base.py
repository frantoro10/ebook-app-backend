# Este script funciona como "indice" de los modelos para luego pasarlos a Alembic, asi evito tener que importar mil modelos en el env de alembic

from app.db.session import Base

from app.models import users
