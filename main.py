import discord
from discord.ext import commands
import asyncio

TOKEN = ""

intents = discord.Intents.default()
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logado como {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def nukar(ctx):
    await ctx.send(
        "⚠️ **CONFIRMAÇÃO NECESSÁRIA**\n"
        "Digite `CONFIRMAR` em até 10 segundos para deletar TODOS os canais."
    )

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await bot.wait_for("message", timeout=10.0, check=check)

        if msg.content == "CONFIRMAR":
            await ctx.send("💣 Iniciando deleção de canais...")

            for canal in ctx.guild.channels:
                try:
                    await canal.delete()
                    await asyncio.sleep(0.7)  # evita rate limit
                except Exception as e:
                    print(f"Erro ao deletar {canal.name}: {e}")

        else:
            await ctx.send("❌ Cancelado.")

    except asyncio.TimeoutError:
        await ctx.send("⌛ Tempo esgotado. Operação cancelada.")

bot.run(TOKEN)
