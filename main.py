import discord
import random
import os
from discord.ext import commands

TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix="-", intents=intents)

def get_result(percentage):
    if percentage <= 25:
        return {"message": "علاقتكم أضعف من واي فاي الجار، بلوكو بعض وارتاحو 💀", "color": 0xFF0000}
    elif percentage <= 50:
        return {"message": "تعرفون بعض بس ما تبون تعترفون، محرجين ولا إيش؟ 😐", "color": 0xFF8C00}
    elif percentage <= 75:
        return {"message": "ترد رسايله قبل رسايل أمك وتقول أصدقاء؟ أمك تبكي الحين 😭😂", "color": 0xFFFF00}
    elif percentage <= 90:
        return {"message": "لو كان في محكمة للإنكار، انتوا أول المتهمين! 😭🔥", "color": 0x00FF7F}
    elif percentage <= 99:
        return {"message": "واحد بالمية ناقص؟! شنو تنطرون، موافقة الأهل؟! 😭🔥", "color": 0x00BFFF}
    else:
        return {"message": "خلاص تزوجوا وخلونا نرتاح منكم 😂💒", "color": 0xFF69B4}

@bot.command(name="صداقة")
async def friendship(ctx, user1: discord.Member = None, user2: discord.Member = None):
    if user1 is None or user2 is None:
        await ctx.send("فشل تشغيلي، منشن شخصين يا فاشل 💀😂")
        return

    if user1.id == user2.id:
        await ctx.send("حتى الفلاح عنده جار يمنشنه 💀😂")
        return

    if user1.id == bot.user.id or user2.id == bot.user.id:
        await ctx.send("العبد يمنشن سيده؟ يلا اشتغل يا فلاح 💀")
        return

    percentage = random.randint(1, 100)
    result = get_result(percentage)

    filled = int(percentage / 10)
    bar = "█" * filled + "░" * (10 - filled)

    embed = discord.Embed(
        title="💞 نسبة الصداقة",
        description=f"**{user1.display_name}** و **{user2.display_name}**\n\n`{bar}` **{percentage}%**\n\n{result['message']}",
        color=result["color"]
    )
    await ctx.send(embed=embed)

@bot.event
async def on_ready():
    print(f"البوت شغال: {bot.user}")

bot.run(TOKEN)
