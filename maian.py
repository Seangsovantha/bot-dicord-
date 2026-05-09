import os

import discord
from discord.ext import commands


TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")


if not TOKEN:
    raise RuntimeError("Set the DISCORD_TOKEN environment variable before running the bot.")

bot.run(TOKEN)
