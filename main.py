import discord
import random
import os
from discord.ext import commands

TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix="-", intents=intents)

friendship_data = {}

def get_pair_key(id1, id2):
    return f"{min(id1, id2)}-{max(id1, id2)}"

def add_interaction(id1, id2):
    key = get_pair_key(id1, id2)
    friendship_data[key] = friendship_data.get(key, 0) + 1
    return friendship_data[key]

def calc_percentage(interactions):
    percentage = min(int((interactions / 50) * 100), 99)
    percentage += random.randint(-3, 3)
    return max(1, min(percentage, 100))

def get_result(percentage):
    if percentage <= 25:
        return {
            "message": "علاقتكم أضعف من واي فاي الجار، بلوكو بعض وارتاحو 💀",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513969090514129066/Screenshot_------_com.anthropic.claude-edit.jpg?ex=6a29a917&is=6a285797&hm=efe5d06ad6b27be21643af1210de391a20bd72894391a447c810e1c293668969&",
            "color": 0xFF0000
        }
    elif percentage <= 50:
        return {
            "message": "تعرفون بعض بس ما تبون تعترفون، محرجين ولا إيش؟ 😐",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513968729170378752/Screenshot_------_com.anthropic.claude-edit.jpg?ex=6a29a8c1&is=6a285741&hm=3cde597a8a0e27c37fbc1282de99e03a675c38d9dff588ff7af32fb9c75d47bd&",
            "color": 0xFF8C00
        }
    elif percentage <= 75:
        return {
            "message": "ترد رسايله قبل رسايل أمك وتقول أصدقاء؟ أمك تبكي الحين 😭😂",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513969090929098892/Screenshot_------_com.anthropic.claude-edit.jpg?ex=6a29a917&is=6a285797&hm=d5449536542d442134e2143717b197580f70ec7f2745325d6c52c658c6d96d4a&",
            "color": 0xFFFF00
        }
    elif percentage <= 90:
        return {
            "message": "لو كان في محكمة للإنكار، انتوا أول المتهمين! كل الناس شايفة غيركم 😭🔥",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513969347465580724/Screenshot_------_com.anthropic.claude-edit.jpg?ex=6a29a954&is=6a2857d4&hm=db6ad04032ac19040bc1933e8f1e86937c78fe4311ec482449304c36069f2124&",
            "color": 0x00FF7F
        }
    elif percentage <= 99:
        return {
            "message": "واحد بالمية ناقص؟! شنو تنطرون، موافقة الأهل؟! 😭🔥",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513969347775828159/Screenshot_------_com.anthropic.claude-edit.jpg?ex=6a29a954&is=6a2857d4&hm=ee790d8d81ae92288436b0dad2a0c4fb55486628116ca0b6a61565ecd28b6887&",
            "color": 0x00BFFF
        }
    else:
        return {
            "message": "خلاص تزوجوا وخلونا نرتاح منكم، تعبنا نشوف اللي انتوا ما تشوفونه 😂💒",
            "image": "https://cdn.discordapp.com/attachments/1498329259507319015/1513968728860135577/Screenshot_------_com.anthropic.claude-edit.jpg?ex=6a29a8c1&is=6a285741&hm=b48b12d7c0f44055abd16cb797104bceed47034045b17d14fd5cd36fbfb28203&",
            "color": 0xFF69B4
        }

@bot.command(name="صداقة")
async def friendship(ctx, user1: discord.Member = None, user2: discord.Member = None):
    if user1 is None or user2 is None:
        await ctx.send("فشل تشغيلي، منشن شخصين يا فاشل 💀😂")
        return

    if user1.id == user2.id:
        await ctx.send("حتى الفلاح عنده جار يمنشنه 💀😂")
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
