from telethon.sync import TelegramClient
from telethon.tl.functions.messages import SendMessageRequest
import asyncio

api_id = '23266897'
api_hash = '26ee63262a2274088768653a14fa6b35'

link = 'https://t.me/BlackVarmirGroupfor'
text_message = 'sdjoafhsdklaaaaaaaaaaaaaaaaaaaaaaksfjsdfkjsdhl;gdhlsghsahglsdlkldh'

proxy = ('socks5', '77.221.154.122', 1080, 'admin', 'Mair558807.')

client = TelegramClient('session_name', api_id, api_hash)

async def main():

    await client.start()

    group_entity = await client.get_entity(link)
    participants = await client.get_participants(group_entity)

    for participant in participants:
        try:
            await client(SendMessageRequest(
                peer=participant,
                message= text_message
            ))
            print(f"Повідомлення надіслано користувачу з ID:{participant.id}")
            await asyncio.sleep(1)
        except Exception as e:
            print(f"Помилка для {participant.id}: {e}")

with client:
    client.loop.run_until_complete(main())