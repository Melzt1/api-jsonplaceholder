from peewee import AutoField, DecimalField

from datos.modelos.models import BaseModel


class Geo(BaseModel):
    id = AutoField()
    lat = DecimalField(max_digits=10, decimal_places=7)
    lng = DecimalField(max_digits=10, decimal_places=7)

    class Meta:
        table_name = "geo"
        indexes = (
            (("lat", "lng"), True),
        )
