from peewee import AutoField, CharField, ForeignKeyField

from datos.modelos.models import BaseModel
from datos.modelos.user import User


class Album(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    
    id_user = ForeignKeyField(
        User,
        field=User.id,
        column_name="id_user",
        backref="albums",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "albums"
