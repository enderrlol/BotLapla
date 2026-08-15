import discord
from discord.ext import commands, tasks
from mcstatus import JavaServer
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

IP_MINECRAFT = "mc.shadowcrafts.net"

# Datos guardados del servidor
servidor_online = False
jugadores_online = 0
jugadores_max = 0


@bot.event
async def on_ready():
    print(f"¡Bot conectado como {bot.user}!")
    actualizar_servidor.start()


@tasks.loop(seconds=1)
async def actualizar_servidor():
    global servidor_online
    global jugadores_online
    global jugadores_max

    try:
        server = JavaServer.lookup(IP_MINECRAFT)
        status = await server.async_status()

        servidor_online = True
        jugadores_online = status.players.online
        jugadores_max = status.players.max

    except Exception:
        servidor_online = False
        jugadores_online = 0
        jugadores_max = 0


@bot.command()
async def ip(ctx):

    if servidor_online:
        estado = "<:Llave_LC:1537841756874477708> **Estado:** <:Verificado_LC:1537840685993168957> Online"
        conectados = f"<:Personas_LC:1537842183489585162> **Conectados:** `{jugadores_online}/{jugadores_max}`"

    else:
        estado = "<:Llave_LC:1537841756874477708> **Estado:** <:No_LC:1537847692120821893> Offline"
        conectados = "<:Personas_LC:1537842183489585162> **Conectados:** `0/0`"

    mensaje = (
        "<:Link_LC:1537841904639680563> **INFORMACIÓN SHADOW CRAFT**\n\n"
        f"> <:Java_LC:1537866166150635520> **IP:** mc.shadowcrafts.net\n"
        f"> <:Bedrock_LC:1537972700360867971> **Puerto:** Próximamente\n"
        f"> {conectados}\n"
        f"> {estado}\n"
        "> <:Mundo_LC:1537842816670236805> **Modalidades:** Semi Anarquico, Survival custom, Super FFA, Más proximamente."
    )

    await ctx.send(mensaje)


bot.run(os.getenv("shared.DISCORD_TOKEN"))