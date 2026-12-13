# This example requires the 'message_content' intent.

import discord
import os
from dotenv import load_dotenv

# Load .env variables into venv
load_dotenv()

api_key = os.getenv("BOT_TOKEN")

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        print(f'Message from {message.author}: {message.content}')

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(api_key)

