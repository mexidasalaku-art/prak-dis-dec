import asyncio

from gql import Client, gql
from gql.transport.aiohttp import AIOHTTPTransport


async def main():
    # Tentukan transport ke endpoint GraphQL
    transport = AIOHTTPTransport(url="http://localhost:8000/graphql")

    # Buat GraphQL client dengan transport tersebut
    client = Client(transport=transport)

    # Query GraphQL (Strawberry otomatis mengubah kode_dept -> kodeDept)
    query = gql(
        """
        query getSdms {
            sdms {
                id
                kodeDept
                npp
                nama
                aktif
                gaji
            }
        }
        """
    )

    async with client as session:
        result = await session.execute(query)
        print(result)


asyncio.run(main())
