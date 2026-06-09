import discord
import random
import json
import os
from discord.ext import commands

TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix="-", intents=intents)

DATA_FILE = "friendship_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_pair_key(id1, id2):
    return f"{min(id1, id2)}-{max(id1, id2)}"

def add_interaction(id1, id2):
    data = load_data()
    key = get_pair_key(id1, id2)
    data[key] = data.get(key, 0) + 1
    save_data(data)
    return data[key]

def calc_percentage(interactions):
    percentage = min(int((interactions / 50) * 100), 99)
    percentage += random.randint(-3, 3)
    return max(1, min(percentage, 100))

def get_result(percentage):
    if percentage <= 25:
        return {
            "message": "علاقتكم أضعف من واي فاي الجار، بلوكو بعض وارتاحو 💀",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513960218466320578/image0.jpg",
            "color": 0xFF0000
        }
    elif percentage <= 50:
        return {
            "message": "تعرفون بعض بس ما تبون تعترفون، محرجين ولا إيش؟ 😐",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513960559798780026/image0.jpg",
            "color": 0xFF8C00
        }
    elif percentage <= 75:
        return {
            "message": "ترد رسايله قبل رسايل أمك وتقول أصدقاء؟ أمك تبكي الحين 😭😂",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513960746730389705/image0.jpg",
            "color": 0xFFFF00
        }
    elif percentage <= 90:
        return {
            "message": "لو كان في محكمة للإنكار، انتوا أول المتهمين! كل الناس شايفة غيركم 😭🔥",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513960902276415640/image0.jpg",
            "color": 0x00FF7F
        }
    elif percentage <= 99:
        return {
            "message": "واحد بالمية ناقص؟! شنو تنطرون، موافقة الأهل؟! 😭🔥",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513961070815871037/image0.jpg",
            "color": 0x00BFFF
        }
    else:
        return {
            "message": "خلاص تزوجوا وخلونا نرتاح منكم، تعبنا نشوف اللي انتوا ما تشوفونه 😂💒",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513961246691561603/image0.jpg",
            "color": 0xFF69B4
        }

@bot.command(name="صداقة")
async def friendship(ctx, user1: discord.Member = None, user2: discord.Member = None):
    if user1 is None or user2 is None:
        await ctx.send("فشل تشغيلي، منشن شخصين يا فاشل 💀😂")
        return
    if user1.id == user2.id:
        await ctx.send("ما تقدر تتحقق من صداقة شخص مع نفسه 😂")
        return
    interactions = add_interaction(user1.id, user2.id)
    percentage = calc_percentage(interactions)
    result = get_result(percentage)
    filled = int(percentage / 10)
    bar = "█" * filled + "░" * (10 - filled)
    embed = discord.Embed(
        title="💞 نسبة الصداقة",
        description=f"**{user1.display_name}** و **{user2.display_name}**\n\n`{bar}` **{percentage}%**\n\n{result['message']}",
        color=result["color"]
    )
    embed.set_footer(text=f"تفاعلاتكم: {interactions} 🔥")
    embed.set_image(url=result["image"])
    await ctx.send(embed=embed)

@bot.event
async def on_ready():
    print(f"البوت شغال: {bot.user}")

bot.run(TOKEN)
