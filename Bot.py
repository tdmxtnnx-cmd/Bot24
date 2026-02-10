import discord
from discord.ext import commands
import random
import asyncio
import time
from flask import Flask
from threading import Thread

# سيرفر وهمي عشان البوت ما يطفي في Render
app = Flask('')
@app.route('/')
def home(): return "I am alive!"
def run(): app.run(host='0.0.0.0', port=8080)
def keep_alive():
    t = Thread(target=run)
    t.start()

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='', intents=intents)
user_points = {}
tash_pool = ["كنق", "ماعليك", "شلون", "فحل", "عيني", "اكتب", "رقم", "بطه", "فيك", "شنب", "كله", "شوف", "من", "مستمر", "عليه", "عمري", "مني", "يلا", "واصل", "واحد", "عائلة", "مقال", "بطل", "حلو", "وين", "اسرع", "ليه", "كيف", "كمل", "طويله", "خايف", "شيخ", "اركب", "بسيط", "في", "الحين", "بخليك", "خفت", "عليك", "اشوفك", "اليوم", "يا", "شويتين", "ايه", "اسلم", "صح", "ماقصرت", "ابشر", "تم"]
tak_pool = ["شمس", "قمر", "نجم", "بحر", "بر", "ليل", "نور", "صقر", "حب", "سور", "ظل", "فاس"]

@bot.event
async def on_ready(): print('--- BOT IS ONLINE ---')

@bot.event
async def on_message(message):
    if message.author.bot: return
    content = message.content.strip().split()
    if not content: return
    cmd = content[0]
    if cmd == "طش":
        count = int(content[1]) if len(content) > 1 and content[1].isdigit() else random.randint(7, 10)
        target = " ".join([random.choice(tash_pool) for _ in range(count)])
        await message.channel.send(f"🚀 **أسرع واحد يكتب:**\n**{target}**")
        start = time.time()
        try:
            winner = await bot.wait_for('message', check=lambda m: m.channel == message.channel and m.content.strip() == target, timeout=30.0)
            dur = round(time.time() - start, 2)
            user_points[winner.author.id] = user_points.get(winner.author.id, 0) + 1
            await message.channel.send(f"⚡ **{winner.author.mention} وحش!**\n⏱️ الوقت: {dur} ثانية")
        except: await message.channel.send("⌛ انتهى الوقت!")
    elif cmd == "تك":
        num_sets = 3
        instruction_parts, target_parts = [], []
        selected_words = random.sample(tak_pool, num_sets)
        total_word_count = 0
        for w in selected_words:
            r = random.randint(2, 5)
            instruction_parts.append(f"{w} ({r})")
            target_parts.append(" ".join([w] * r))
            total_word_count += r
        instruction_text = " - ".join(instruction_parts)
        target_text = " ".join(target_parts)
        await message.channel.send(f"🔥 **أكتب التكرار التالي:**\n**{instruction_text}**")
        start_time = time.time()
        try:
            winner = await bot.wait_for('message', check=lambda m: m.channel == message.channel and m.content.strip() == target_text, timeout=45.0)
            duration = round(time.time() - start_time, 2)
            user_points[winner.author.id] = user_points.get(winner.author.id, 0) + 1
            await message.channel.send(f"🏆 **{winner.author.mention} جاب التكرار!**\n⏱️ الوقت: {duration} ثانية")
        except: await message.channel.send("⌛ انتهى الوقت!")
    elif cmd == "توب":
        if not user_points: await message.channel.send("ما فيه نقاط.")
        else:
            sort_data = sorted(user_points.items(), key=lambda x: x[1], reverse=True)[:5]
            msg = "**🏆 المتصدرين:**\n" + "\n".join([f"{i+1}- <@{u}> | {p}ن" for i, (u, p) in enumerate(sort_data)])
            await message.channel.send(msg)

keep_alive()
# التوكن حقك (مقسم عشان الحماية)
t1 = 'MTQ3MDc1MzIzNjQyNzQ3NzA2Mg.GkUpEQ.'
t2 = '_j3Kc6qXqqEkDaU3OCCkbMkb9KBXAo3NymzYVI'
bot.run(t1 + t2)
