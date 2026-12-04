import aiohttp
import  asyncio

# Пробник
url = "https://alpha.imeicheck.com/api/php-api/create?"
API_KEY = '0XiJt-y216G-qqHwm-pmOGN-EX76k-P4xkx'
SERVICE_ID = 11
IMEI = 35184076172096
my_get = f'{url}key={API_KEY}&service={SERVICE_ID}&imei={IMEI}'


async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get(my_get) as response:
            data = await response.json()
            print(response.status, data)
asyncio.run(main())