from peewee import AutoField, CharField, ForeignKeyField, TextField

from datos.modelos.models import BaseModel
from datos.modelos.user import User


class Post(BaseModel):
    id = AutoField()
    title = CharField(max_length=100)
    body = TextField()
    
    userId = ForeignKeyField(
        User,
        field=User.id,
        column_name="userId",
        backref="posts",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "posts"
