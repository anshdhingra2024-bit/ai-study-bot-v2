import discord
import os
from groq import Groq
from dotenv import load_dotenv
from prompts import study_prompt

# Load environment variables
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Groq client
client_groq = Groq(api_key=GROQ_API_KEY)

# Discord setup
intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    user_input = message.content

    async with message.channel.typing():
        try:
            response = client_groq.chat.completions.create(
                model="llama-3.1-8b-instant",   # ✅ UPDATED MODEL
                messages=study_prompt(user_input),
                temperature=0.7,
                max_tokens=1500
            )

            reply = response.choices[0].message.content

            # 🔥 Fix Discord 2000 character limit
            for chunk in [reply[i:i+1900] for i in range(0, len(reply), 1900)]:
                await message.channel.send(chunk)

        except Exception as e:
            await message.channel.send(f"Error: {str(e)}")

bot.run(DISCORD_TOKEN)