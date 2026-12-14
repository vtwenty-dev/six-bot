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

bot = commands.Bot(command_prefix='!', intents=intents)

# region Dice Commands

@bot.command(='d4')
async def _d4(ctx):
    pass

@bot.command(='d6')
async def _d6(ctx):
    pass

@bot.command(='d8')
async def _d8(ctx):
    pass

@bot.command(='d10')
async def _d10(ctx):
    pass

@bot.command(='d%')
async def _dpercentile(ctx):
    pass

@bot.command(='d12')
async def _d12(ctx):
    pass

@bot.command(='d20')
async def _d20(ctx):
    pass

# endregion

@bot.command(='remindme')
async def _remindme(ctx, name: str = "", timeframe):
    pass

client = MyClient(intents=intents)
client.run(api_key)

