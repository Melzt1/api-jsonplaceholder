from peewee import AutoField, CharField

from datos.modelos.models import BaseModel


class Company(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    catch_phrase = CharField(max_length=255)
    bs = CharField(max_length=255)

    class Meta:
        table_name = "company"
