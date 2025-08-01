import os
import discord
from discord.ext import commands

TOKEN = os.environ.get("DISCORD_TOKEN")  # Secrets에서 불러오기

bot = commands.Bot(command_prefix="!")

@bot.event
async def on_ready():
    print(f"로그인 성공: {bot.user}")

@bot.command()
async def 안녕(ctx):
    await ctx.send("안녕하세요! 저는 Replit에서 실행 중이에요 🤖")

bot.run(TOKEN)

