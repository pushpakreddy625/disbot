import os
import discord
from dotenv import load_dotenv

# Load the hidden .env file
load_dotenv()

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith('$hello'):
            await message.channel.send(f"Hello {message.author.mention}!")

intents = discord.Intents.default()
intents.message_content = True 

client = MyClient(intents=intents)

# Pull the token safely from your local .env file
TOKEN = os.getenv('DISCORD_TOKEN')
client.run(TOKEN)



