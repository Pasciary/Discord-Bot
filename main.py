import discord
from discord.ext import commands, tasks

import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv('token_bot')
canal_teste = int(os.getenv('canal_teste'))

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)



@bot.event
async def on_ready():
    enviar_mensagem.start()
    print("Bot inicializado com sucesso")

@bot.event
async def on_message(msg:discord.Message):
    if msg.author.bot:
        return  
    await msg.reply(f"O usuário {msg.author.mention} enviou a mensagem no canal: {msg.channel.name}")

@bot.event
async def on_member_join(membro:discord.Member):
    canal=bot.get_channel(canal_teste)
    await canal.send(f'{membro.mention} entrou no servidor')

@bot.event
async def on_reaction_add(reacao:discord.Reaction, membro:discord.Member):
    await reacao.message.reply(f'O membro {membro.name} reagiu a menssagem com {reacao.emoji}')





@bot.command()
async def ola(ctx:commands.Context):
    nome = ctx.author.global_name
    await ctx.reply(f"Olá, {nome} Tudo bem?")

@bot.command()
async def falar(ctx:commands.Context, *, texto): # não separa por expaço
    await ctx.send(texto)

@bot.command()
async def soma(ctx:commands.Context, num1:int, num2:int): # não separa por espaço
    soma = num1 + num2
    await ctx.send(f' a soma entre {num1} e {num2} é igual a: {soma}')



@tasks.loop(seconds=5)
async def enviar_mensagem():
    canal=bot.get_channel(canal_teste)
    await canal.send("mensagem programada")




bot.run(token)
