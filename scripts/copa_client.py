import aiocoap
import asyncio

async def main():
    protocol = await aiocoap.Context.create_client_context()
    request = aiocoap.Message(code=aiocoap.GET, uri="coap://localhost/sensor")

    try:
        response = await protocol.request(request).response
        print("Resposta:", response.payload.decode())
    except Exception as e:
        print("Erro:", e)

if __name__ == "__main__":
    asyncio.run(main())
