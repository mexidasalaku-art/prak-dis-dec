import typing

import strawberry
from sqlmodel import Field, Session, SQLModel, create_engine, select


# Model tabel database (SQLModel)
class Sdm(SQLModel, table=True):
    __tablename__ = "sdm"

    id: int | None = Field(default=None, primary_key=True)
    kode_dept: str
    npp: str
    nama: str
    aktif: bool
    gaji: float


# Tipe GraphQL (Strawberry), dipisah dari model database
@strawberry.type
class SdmType:
    id: int
    kode_dept: str
    npp: str
    nama: str
    aktif: bool
    gaji: float


engine = create_engine("sqlite:///departemen-sdm.db")


def get_sdms() -> typing.List[SdmType]:
    with Session(engine) as session:
        statement = select(Sdm)
        results = session.exec(statement).all()
        return [
            SdmType(
                id=r.id,
                kode_dept=r.kode_dept,
                npp=r.npp,
                nama=r.nama,
                aktif=r.aktif,
                gaji=r.gaji,
            )
            for r in results
        ]


@strawberry.type
class Query:
    sdms: typing.List[SdmType] = strawberry.field(resolver=get_sdms)


schema = strawberry.Schema(query=Query)
