import discord
from discord.ext import commands
from discord.ui import Button, View
import random
import asyncio
import aiohttp
from dotenv import load_dotenv
import os

load_dotenv('.env')
intents = discord.Intents.default()
client = discord.Client(intents=intents)
client = commands.Bot(command_prefix=commands.when_mentioned, intents=intents)
client.remove_command("help")

@client.event
async def on_ready():
    await client.change_presence(activity=discord.CustomActivity(name="Watching my wall"))
    print("Trump Bot [Discord] Bot is Ready")

@client.command()
async def help(ctx):
    embed = discord.Embed(title="Trump Bot", description="help - this message\nping - Check the latency\nbotinfo - information about the bot\nasktrump - ask trump about stuff\nwall - shows a picture of Trumps wall.\nstatus - Change the status of the bot", color=(16711680))
    await ctx.send(embed=embed)

@client.command()
async def ping(ctx):
    await ctx.send(f'PONG!\nLatency: {round(client.latency * 1000)}ms')

@client.command()
async def botinfo(ctx):
    button = Button(label="Invite The Bot", url=f"https://discord.com/api/oauth2/authorize?client_id={client.user.id}&permissions=0&scope=bot%20applications.commands")
    view = View()
    view.add_item(button)
    embed = discord.Embed(title="Trump Bot Information", description="I am trump bot. I was coded for sh!ts and giggles. Originally coded with Python 3.5.3/3.7.x but now coded with Python 3.10.11. Developed by matthewsdevelopment", color=(16711680))
    embed.add_field(name="Stats", value=f"Latency: {round(client.latency * 1000)}ms", inline=False)
    embed.add_field(name="Links", value=f"Source Code: https://github.com/MatthewsDevelopment/TrumpBot", inline=False)
    embed.add_field(name="Disclaimer", value="THIS BOT WAS MADE AS A JOKE AND SHOULD NOT BE TAKEN TOO SERIOUSLY. ANYTHING SAID IN THIS BOT DOES NOT SHARE MY REAL POLITICAL OPINION  WITH DONALD TRUMP.", inline=False)
    await ctx.send(embed=embed, view=view)

@client.command()
async def asktrump(ctx, *, question):
    responses = ["I will build a big wall",
                 "The GREATEST",
                 "CHEESEBURGERS",
                 "Your Pathetic",
                 "IDIOTS",
                 "Security",
                 "ILLEGAL",
                 "BIASED",
                 "CBS",
                 "ISIS",
                 "Doing Poorly",
                 "EMBARRASSING",
                 "THE REALEST",
                 "BAN",
                 "TERROR",
                 "THE BEST",
                 "FAKE NEWS",
                 "I TAKE NO RESPONSIBILITY",
                 "KKK",
                 "RIGGED",
                 "CNN",
                 "SUCCESS",
                 "STUPID",
                 "THE REALIST",
                 "PUTIN",
                 "PATHETIC",
                 "NO",
                 "LIES",
                 "PRISON",
                 "GOVERNMENT SHUTDOWN",
                 "BUSH",
                 "A HOAX",
                 "WALL",
                 "ABC",
                 "WATER TURNED THE FROGS GAY",
                 "CLINTON",
                 "FANTASTIC JOB",
                 "UKRAINE",
                 "LIABILITY",
                 "MESS",
                 "NATIONAL",
                 "SWEDEN",
                 "FAKE MEDIA",
                 "NORTH KOREA",
                 "UNFAIR",
                 "MISS UNIVERSE",
                 "BIGLY",
                 "DEMOCRAT",
                 "LIAR",
                 "GERMANY",
                 "IMMIGRANTS",
                 "OIL",
                 "FANTASTIC JOB",
                 "WITCH HUNT",
                 "VICTORY",
                 "NUKE",
                 "ORDER",
                 "PEDOPHILE"]
    await ctx.send(f'Question: {question}\nAnswer: {random.choice(responses)}')

@asktrump.error
async def asktrump_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):  
        embed = discord.Embed(title="ARGUMENTS REQUIRED", description="asktrump <question>", color=(16711680))
        await ctx.send(embed=embed)
    else:
        raise error

@client.command()
async def wall(ctx):
    await ctx.send("My Wall\nhttps://encrypted-tbn0.gstatic.com/images?q=tbn%3AANd9GcR6tC8Bzfz_PgdGK6KivPXG8ZpjO3kG9633bHl_jwzxU1BIBoLa&usqp=CAU")



# Change this to your actual Discord user IDs
matthewdevstaff = [815684414045552680, 724723809218723970]

@client.command()
async def status(ctx, value="", *, statustext):
    if ctx.author.id in matthewdevstaff:
        if value == "watch":
            await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{statustext}"))
            await ctx.send("My Status is Successfully Changed")
            return
        if value == "listen":
            await client.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name=f"{statustext}"))
            await ctx.send("My Status is Successfully Changed")
            return
        if value == "play":
            await client.change_presence(activity=discord.Game(name=f"{statustext}"))
            await ctx.send("My Status is Successfully Changed")
            return
        if value == "custom":
            await client.change_presence(activity=discord.CustomActivity(name=f"{statustext}"))
            await ctx.send("My Status is Successfully Changed")
            return
    else:
        await ctx.send("Only Matthews Development Staff members can use this command")
        return

@client.command()
async def streamstatus(ctx):
    if ctx.author.id in matthewdevstaff:
        await client.change_presence(activity = discord.Streaming(name = "my wall", url = "https://www.youtube.com/watch?v=49D8yyvFhjM"))
    else:
        await ctx.send("Only Matthews Development Staff members can use this command")
        return





TOKEN = os.getenv("DISCORDBOTTOKEN")
client.run(TOKEN)
