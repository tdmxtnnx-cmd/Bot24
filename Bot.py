import discord
from discord.ext import commands
import random
import asyncio
import time

# --- التوكن الجديد حقك ---
TOKEN = 'MTQ3MDc1MzIzNjQyNzQ3NzA2Mg.GENjGv.OB6DMIpk6zjkw0o1G-NfkObTfV3sw-yGBHiVIQ'
prefix = '.'
intents = discord.Intents.all()
bot = commands.Bot(command_prefix=prefix, intents=intents)

# قاعدة البيانات (القاموس)
game_data = {'طش': [], 'تك': [], 'ويك': [], 'صع': [], 'جم': [], 'عش': []}
active_tours = {} 

def load_clean_data():
    try:
        # هنا البوت يفتح ملف الذهب اللي نظفناه
        with open("Kira_dictionary.txt", "r", encoding="utf-8") as f:
            for line in f:
                if "~" in line:
                    parts = line.split("~", 1)
                    key = parts[0].strip()
                    content = parts[1].strip()
                    if key in game_data:
                        game_data[key].append(content)
        print(f"✅ تم تحميل قاعدة البيانات: {sum(len(v) for v in game_data.values())} جملة جاهزة!")
    except FileNotFoundError:
        print("❌ وين ملف Kira_dictionary.txt؟ حطه جنب الكود عشان يشتغل!")

# ميزة تسهيل الحروف (ئ=ي، ة=ه) عشان ما يتعبون اللاعبين
def normalize_text(txt):
    return txt.replace('ئ', 'ي').replace('ة', 'ه').replace('أ', 'ا').replace('إ', 'ا').strip()

@bot.event
async def on_ready():
    load_clean_data()
    print(f'🚀 {bot.user.name} أونلاين! جاري جلد الديسكورد...')

# --- المحرك الرئيسي للعبة ---
async def start_round(ctx, section_key):
    if not game_data[section_key]:
        return await ctx.send(f"⚠️ قسم `{section_key}` ما فيه مقالات حالياً!")

    # اختيار جملة عشوائية من الـ 100 مقال أو أكثر الموجودة بالملف
    sentence = random.choice(game_data[section_key])
    
    embed = discord.Embed(title=f"قسم: {section_key}", description=f"**اكتب الجملة التالية:**\n\n`{sentence}`", color=0x3498db)
    embed.set_footer(text="أسرع واحد يكتبها يا وحش!")
    await ctx.send(embed=embed)

    start_time = time.time()

    def check(m):
        return m.channel == ctx.channel and normalize_text(m.content) == normalize_text(sentence) and not m.author.bot

    try:
        msg = await bot.wait_for('message', check=check, timeout=45.0)
        end_time = time.time()
        duration = round(end_time - start_time, 2)

        # منع النسخ (ميزة كيرا الأصلية)
        if duration < 0.4:
            return await ctx.send(f"🚨 {msg.author.mention} **ممنوع النسخ يا هطف! ارفسوه!**")

        # حساب السرعة
        words = len(sentence.split())
        wpm = round((words / duration) * 60)

        await ctx.send(f"✅ **صح!** {msg.author.mention}\n⏱️ الوقت: `{duration} ثانية` | ⚡ السرعة: `{wpm} WPM`")

        # نظام الجولات
        if ctx.channel.id in active_tours:
            tour = active_tours[ctx.channel.id]
            tour['scores'][msg.author.id] = tour['scores'].get(msg.author.id, 0) + 1
            
            if tour['scores'][msg.author.id] >= tour['target']:
                await ctx.send(f"🏆 **انتهت الجولة! الفائز بالمركز الأول: {msg.author.mention}**")
                del active_tours[ctx.channel.id]
            else:
                await ctx.send(f"📊 نقاطك الحالية: `{tour['scores'][msg.author.id]}/{tour['target']}`")

    except asyncio.TimeoutError:
        await ctx.send(f"⌛ انتهى الوقت! محد عرف يكتبها. الجملة كانت:\n`{sentence}`")

# --- الأوامر المنسوخة من كيرا ---

@bot.command(name="طش")
async def cmd_tash(ctx): await start_round(ctx, 'طش')

@bot.command(name="تك")
async def cmd_tik(ctx): await start_round(ctx, 'تك')

@bot.command(name="ويكي")
async def cmd_wiki(ctx): await start_round(ctx, 'ويك')

@bot.command(name="صع")
async def cmd_sa3(ctx): await start_round(ctx, 'صع')

@bot.command(name="جمله") # للي يبي جمل قصيرة
async def cmd_jam(ctx): await start_round(ctx, 'جم')

@bot.command()
async def جوله(ctx, points: int = 5):
    if ctx.channel.id in active_tours:
        return await ctx.send("❌ فيه جولة شغالة!")
    active_tours[ctx.channel.id] = {'target': points, 'scores': {}}
    await ctx.send(f"🏁 **بدأت جولة جديدة!** الهدف: `{points}` نقاط. يالله ابدأوا بـ .طش أو .ويكي")

@bot.command()
async def الغاء(ctx):
    if ctx.channel.id in active_tours:
        del active_tours[ctx.channel.id]
        await ctx.send("🚫 تم إلغاء الجولة.")

bot.run(TOKEN)
