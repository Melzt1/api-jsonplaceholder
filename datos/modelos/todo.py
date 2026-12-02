from peewee import AutoField, BooleanField, CharField, ForeignKeyField

from datos.modelos.models import BaseModel
from datos.modelos.user import User


class Todo(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    completed = BooleanField(default=False)
    
    id_user = ForeignKeyField(
        User,
        field=User.id,
        column_name="id_user",
        backref="todos",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "todos"
