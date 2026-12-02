from peewee import AutoField, CharField, ForeignKeyField

from datos.modelos.album import Album
from datos.modelos.models import BaseModel


class Photo(BaseModel):
    id = AutoField()
    title = CharField(max_length=255)
    url = CharField(max_length=255)
    thumbnail_url = CharField(max_length=255)
    
    id_album = ForeignKeyField(
        Album,
        field=Album.id,
        column_name="id_album",
        backref="photos",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "photos"
