import discord
import google.generativeai as genai
from discord.ext import commands, tasks

# 1. เชื่อมต่อสมอง AI (ใช้ Key เดิมของคุณ)
genai.configure(api_key="AIzaSyCyke3q8drv_2KpRh1G6_bmvPM7GrQB32o")
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. ตั้งค่าการเชื่อมต่อ Discord
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'--- 🦐 น้องกุ้ง ออนไลน์ 24/7 ในชื่อ: {bot.user} ---')
    analysis_job.start()

# 3. ระบบวิเคราะห์ข่าวสารและงานขนส่งอัตโนมัติ (รันทุก 1 ชม.)
@tasks.loop(hours=1)
async def analysis_job():
    print("AI กำลังวิเคราะห์ข้อมูลอัปเดตล่วงหน้า...")

# 4. คำสั่งถาม-ตอบใน Discord
@bot.command()
async def ถาม(ctx, *, text):
    async with ctx.typing():
        response = model.generate_content(f"คุณคือ AI ผู้ช่วยอัจฉริยะ: {text}")
        await ctx.send(f"🦐 **น้องกุ้ง:** {response.text}")

# 5. ใส่ Token ของบอท (เดี๋ยวไปเอากันในขั้นตอนหน้าครับ)
bot.run('YOUR_DISCORD_TOKEN')
