import discord
import os
import random
from discord.ext import commands
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'Hai fatto l\'accesso come {bot.user}')
    print(os.listdir("images"))


@bot.command()
async def ciao(ctx):
    await ctx.send(f'Ciao! Sono un bot {bot.user}!')


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx, list_img = 0):
    immagini = {"images/Il codice non funziona perche - Il codice funziona perche.png": {
                    "rarita": "Comune",
                    "peso": 55,
                    "testo": "Classica domanda da programmatore... | Comune"
                },
                
                "images/Programma finito! - Errore in linea 15.png": {
                    "rarita": "Non comune",
                    "peso": 30,
                    "testo": "Classica delusione... | Non comune"
                }, 
                
                "images/Programma quando funziona tutto al primo tentativo.png": {
                    "rarita": "Rara",
                    "peso": 13,
                    "testo": "OMG questa è una delle cose più rare al mondo! Come questo meme | Raro"
                },
                
                "images/Real programmers vs Using AI to code - UNO MEME.jpg": {
                    "rarita": "Leggendaria",
                    "peso": 2,
                    "testo": "QUESTO È UN VERO PROGRAMMATORE! È LEGGENDARIO COME QUESTO MEME!! | Leggendario"
                }
    }

    nomi_img = list(immagini.keys())
    pesi = [dati["peso"] for dati in immagini.values()]
    
    if list_img == 1:
        await ctx.send(os.listdir("images"))
    else:
        img = random.choices(nomi_img, weights=pesi, k=1)[0]
        with open(img, "rb") as f:
            pictures = discord.File(f)
        
        rarita = immagini[img]["rarita"]
        testo = immagini[img]["testo"]
        
        await ctx.send(
            file=pictures,
            content=f"✨ **Rarità: {rarita}**\n{testo}"
        )
        


def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_fox_image_url():    
    url = 'https://randomfox.ca/floof/'
    res = requests.get(url)
    data = res.json()
    return data['link']

@bot.command('duck')
async def duck(ctx):
    '''Una volta chiamato il comando duck, il programma richiama la funzione get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)
    
@bot.command('dog')
async def duck(ctx):
    '''Una volta chiamato il comando duck, il programma richiama la funzione get_duck_image_url'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)
    
@bot.command('fox')
async def duck(ctx):
    '''Una volta chiamato il comando duck, il programma richiama la funzione get_duck_image_url'''
    image_url = get_fox_image_url()
    await ctx.send(image_url)

bot.run("YOUR TOKEN HERE")
