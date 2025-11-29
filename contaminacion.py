import discord 
from discord.ext import commands 

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="$",intents=intents)

@bot.event 
async def on_ready():
    print(f'hemos iniciado sesion como {bot.user}')

@bot.event
async def hello(ctx):
    await ctx.send("Hola, estoy aqui para ayudarte a reducir residuos y salvar al planeta 😁")

@bot.event
async def consejos(ctx):
    await ctx.send("debes reducir aquellos residuos contaminantes, para eso primero debemos identificarlos, ¿hacemos eso?")

@bot.event
async def si(ctx):
    await ctx.send("primero el mas comun: el plastico, ¿utilizas mucho el plastico en casa?")

@bot.event
async def si(ctx):
    await ctx.send("entonces ya no 😁😁, primero reemplaza las botellas de plastico por botellas de vidrio, son menos contaminantes")

@bot.event
async def listo(ctx):
    await ctx.send("tambien podemos hacer una lista de compras con productos menos contaminantes ¿quieres eso?")

@bot.event
async def si(ctx):
    await ctx.send("aqui tienes algunos productos que no son tan contaminantes: bolsas de compra de tela, envases reutilizables, filtros de agua y calentadores solare")

@bot.event 
async def gracias(ctx):
    await ctx.send("de nada, estoy aqui para cuando me necesites 😊")

bot.run("token")
