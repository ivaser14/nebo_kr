from telethon import TelegramClient, events

# Ваші дані (залишаю як ви просили)
api_id = '30622563'
api_hash = '1298b1587c44279db1b299d6c59887b4'
bot_token = '8981085808:AAGzoXZBh8B5XeKoToBWRs_zXOGOL6HR-Pk'

# ID каналів (переконайтеся, що немає зайвих символів після цифр)
source_channel_id = -1001722422811
target_channel_id = -1003428206607

# Ініціалізація клієнта
client = TelegramClient('session_name', api_id, api_hash).start(bot_token=bot_token)

@client.on(events.NewMessage(chats=source_channel_id))
async def handler(event):
    # Приводимо текст до нижнього регістру для коректного пошуку
    text = event.raw_text.lower()
    
    # Фільтр за фразою
    if "криворізький район" in text:
        await client.send_message(target_channel_id, event.message)
        print("Повідомлення про Криворізький район переслано.")

print("Бот запущений і фільтрує повідомлення...")
client.run_until_disconnected()