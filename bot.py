import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"¡Bot conectado como {bot.user}!")


@bot.command()
async def ip(ctx):

    mensaje = (
        "<:Link_LC:1537841904639680563> **INFORMACIÓN SHADOW CRAFT**\n\n"
        "> <:Java_LC:1537866166150635520> **IP:** mc.shadowcrafts.net\n"
        "> <:Bedrock_LC:1537972700360867971> **Puerto:** Próximamente\n"
        "> <:Mundo_LC:1537842816670236805> **Modalidades:** Semi Anarquico, Survival custom, Super FFA, Más próximamente."
    )

    await ctx.send(mensaje)


bot.run(os.getenv("DISCORD_TOKEN"))