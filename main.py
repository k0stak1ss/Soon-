import asyncio
import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
@commands.has_permissions(administrator=True)
async def dmrole(ctx, role: discord.Role, *, message: str):
    sent = 0
    failed = 0

    for member in role.members:
        if member.bot:
            continue
        try:
            await member.send(message)
            sent += 1
            await asyncio.sleep(1.2)
        except discord.Forbidden:
            failed += 1

    await ctx.send(f"Στάλθηκαν: {sent} | Απέτυχαν: {failed}")

token = os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("Λείπει το DISCORD_TOKEN από τα Environment Variables.")

bot.run(token)
