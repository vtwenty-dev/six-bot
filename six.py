# This example requires the 'message_content' intent.

import discord
import os
import random
from discord.ext import commands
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

@bot.command()
async def test(ctx):
    await ctx.send(f'{ctx.author.mention} has run the test command.')

@bot.command()
async def roll(ctx, dice):
    dice = dice[1:]    # Remove the d
    result = 0
    if d == '%':
        result += random.randint(0, 9) * 10
    result += random.randint(1, dice)
    await ctx.send('You have rolled a dice')
    #await ctx.send(f'{ctx.author.mention} has rolled a {result}!')


@bot.command()
async def remindme(ctx, name, timeframe):
    pass

client = MyClient(intents=intents)
client.run(api_key)

