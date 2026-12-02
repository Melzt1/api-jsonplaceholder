from peewee import AutoField, CharField, ForeignKeyField

from datos.modelos.address import Address
from datos.modelos.company import Company
from datos.modelos.models import BaseModel


class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    username = CharField(max_length=25, unique=True)
    email = CharField(max_length=255, unique=True)
    phone = CharField(max_length=30)
    website = CharField(max_length=100)

    id_address = ForeignKeyField(
        Address,
        field=Address.id,
        column_name="id_address",
        backref="users",
        on_delete="RESTRICT",
    )

    id_company = ForeignKeyField(
        Company,
        field=Company.id,
        column_name="id_company",
        backref="users",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "users"
