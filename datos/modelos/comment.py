from peewee import AutoField, CharField, ForeignKeyField, TextField

from datos.modelos.models import BaseModel
from datos.modelos.post import Post


class Comment(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    email = CharField(max_length=255)
    body = TextField()
    
    id_post = ForeignKeyField(
        Post,
        backref="comments",
        on_delete="RESTRICT"
    )

    class Meta:
        table_name = "comments"
