"""Cantinho da Galera Bot — versão pública de referência.

Bot de Discord em Python para comunidade brasileira de conversa.
O token é lido da variável de ambiente DISCORD_TOKEN (nunca fica no código).
"""

import os
import random

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

SAUDACOES = ["Opaaa! 👋", "Fala aí! 😄", "E aí, galera! 💬"]


@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")


@bot.event
async def on_member_join(member):
    canal = discord.utils.get(member.guild.text_channels, name="geral")
    if canal:
        await canal.send(
            f"Bem-vindo(a) ao Cantinho da Galera, {member.mention}! 💛 "
            "Manda um `!daily` pra pegar suas primeiras moedas 🪙"
        )


@bot.command()
async def oi(ctx):
    """Cumprimenta quem chamou."""
    await ctx.send(random.choice(SAUDACOES))


@bot.command()
async def ping(ctx):
    """Mostra a latência do bot."""
    await ctx.send(f"Pong! 🏓 {round(bot.latency * 1000)}ms")


@bot.command()
async def dado(ctx, lados: int = 6):
    """Rola um dado (padrão: 6 lados)."""
    lados = max(2, min(lados, 100))
    await ctx.send(f"🎲 Você rolou **{random.randint(1, lados)}** (d{lados})")


@bot.command()
async def ajuda(ctx):
    """Lista os comandos disponíveis."""
    await ctx.send(
        "**Comandos do Cantinho** 💬\n"
        "`!oi` — saudação\n"
        "`!ping` — latência\n"
        "`!dado [lados]` — rola um dado\n"
        "`!ajuda` — esta lista"
    )


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Defina a variável de ambiente DISCORD_TOKEN.")
    bot.run(token)
