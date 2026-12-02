from peewee import AutoField, CharField, ForeignKeyField

from datos.modelos.geo import Geo
from datos.modelos.models import BaseModel


class Address(BaseModel):
    id = AutoField()
    street = CharField(max_length=100)
    suite = CharField(max_length=50)
    city = CharField(max_length=80)
    zipcode = CharField(max_length=20)
    
    id_geo = ForeignKeyField(
        Geo,
        field=Geo.id,
        column_name="id_geo",
        backref="addresses",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "address"
