import asyncio
import logging
import time
import random
from aiogram import Bot, Dispatcher, html, F
from aiogram.filters import Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
import httpx

# --- বটের টোকেন এবং এপিআই ইউআরএল কনফিগারেশন ---
BOT_TOKEN = "8810605262:AAHe0EzrPNKkQIGdv3luGcGwODmdGfwQ648"
# লোকালহোস্টে টেস্ট করার জন্য http://127.0.0.1:8000 ব্যবহার করুন। লাইভ হোস্টিং এর পর সেটি পরিবর্তন করবেন।
API_URL = "https://ccc-api-ek3m.onrender.com" 

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

start_time = time.time()

# --- কীবোর্ড লেআউট সমূহ ---
def get_main_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📢 ᴏꜰꜰɪᴄɪᴀʟ ᴄʜᴀɴɴᴇʟ", url="https://t.me/Dark_web658")],
        [InlineKeyboardButton(text="⚙️ ᴠɪᴘ ᴄᴏɴꜱᴏʟᴇ ᴍᴇɴᴜ", callback_data="open_tools"),
         InlineKeyboardButton(text="📈 ꜱʏꜱᴛᴇᴍ ꜱᴛᴀᴛᴜꜱ", callback_data="view_status")]
    ])

def get_back_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="« ʙᴀᴄᴋ ᴛᴏ ᴍᴇɴᴜ", callback_data="back_main")]
    ])

# --- /start কমান্ড ইন্টারফেস ---
@dp.message(Command("start"))
async def start_cmd(message: Message):
    welcome_text = (
        f"👑 {html.bold('ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴄʏʙᴇʀ ᴛᴇᴀᴍ 999 ᴍᴜʟᴛɪ-ꜱᴜɪᴛᴇ')}\n"
        f"🔭 <code>[ ꜱʏꜱᴛᴇᴍ ꜱᴛᴀᴛᴜꜱ: ᴜʟᴛʀᴀ-ᴀᴄᴛɪᴠᴇ ]</code>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🔥 {html.italic('The ultimate premium asynchronous multi-purpose toolkit.')}\n\n"
        f"💳 <b>ᴄᴀʀᴅ ɢᴇɴᴇʀᴀᴛᴏʀ & ᴠᴀʟɪᴅᴀᴛᴏʀ</b>\n"
        f"🏠 <b>ɢʟᴏʙᴀʟ ꜰᴀᴋᴇ ᴀᴅᴅʀᴇꜱꜱ ꜱʏꜱᴛᴇᴍ</b>\n"
        f"🔑 <b>ꜱᴛʀɪᴘᴇ ꜱᴋ ᴋᴇʏ ᴄʜᴇᴄᴋᴇʀ ɢᴀᴛᴇ</b>\n"
        f"🌐 <b>ʜɪɢʜ-ꜱᴘᴇᴇᴅ ᴘʀᴏxʏ ᴘɪɴɢ ᴠᴀʟɪᴅᴀᴛᴏʀ</b>\n"
        f"🛡️ <b>ᴘᴀꜱꜱwᴏʀᴅ ᴄʏʙᴇʀ ꜱᴇᴄᴜʀɪᴛʏ ᴀɴᴀʟʏᴢᴇʀ</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🚀 <b>ᴘᴏwᴇʀ:</b> <code>MAX VIP</code> | <b>ᴇɴɢɪɴᴇ:</b> <code>v4.0.0</code>\n\n"
        f"📢 <i>ᴄʟɪᴄᴋ ᴛʜᴇ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ ᴛᴏ ᴇxᴘʟᴏʀᴇ ᴠɪᴘ ᴛᴏᴏʟꜱ!</i>"
    )
    await message.reply(welcome_text, parse_mode="HTML", reply_markup=get_main_keyboard())

# --- ভিআইপি টুলস মেনু ---
@dp.callback_query(F.data == "open_tools")
async def tools_menu(callback: CallbackQuery):
    tools_text = (
        f"⚡ {html.bold('ᴄʏʙᴇʀ ᴛᴇᴀᴍ 999 - ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴꜱᴏʟᴇ')}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"💳 <b>ᴄᴄ ɢᴇɴᴇʀᴀᴛᴏʀ:</b>\n"
        f"└ <code>/gen [bin] [qty]</code> → <i>Ex: /gen 414720 10</i>\n\n"
        f"🔍 <b>ᴄᴄ ᴠᴀʟɪᴅᴀᴛᴏʀ (ʟᴜʜɴ):</b>\n"
        f"└ <code>/chk [card_number]</code> → <i>Ex: /chk 414720xxxx...</i>\n\n"
        f"🔑 <b>ꜱᴛʀɪᴘᴇ ꜱᴋ ᴄʜᴇᴄᴋᴇʀ:</b>\n"
        f"└ <code>/sk [sk_key]</code> → <i>Checks live/dead status</i>\n\n"
        f"🎲 ʀᴀɴᴅᴏᴍ ʙɪɴ ɢᴇɴ:\n"
        f"└ <code>/bingen</code> → <i>Generates active premium BIN</i>\n\n"
        f"🏠 <b>ꜰᴀᴋᴇ ᴀᴅᴅʀᴇꜱꜱ:</b>\n"
        f"└ <code>/fake [country_code]</code> → <i>Ex: /fake us</i>\n\n"
        f"🛡️ <b>ᴘᴀꜱꜱwᴏʀᴅ ᴀɴᴀʟʏᴢᴇʀ:</b>\n"
        f"└ <code>/analyze [password]</code> → <i>Tests safety score</i>\n\n"
        f"🌐 <b>ᴘʀᴏxʏ ᴄʜᴇᴄᴋᴇʀ:</b>\n"
        f"└ <code>/proxy [ip:port]</code> → <i>Tests ping handshake</i>\n\n"
        f"🔗 <b>ᴜʀʟ ꜱʜᴏʀᴛɴᴇʀ:</b>\n"
        f"└ <code>/short [url]</code> → <i>Generates safe short url</i>\n\n"
        f"📱 <b>ᴜꜱᴇʀ-ᴀɢᴇɴᴛ ɢᴇɴᴇʀᴀᴛᴏʀ:</b>\n"
        f"└ <code>/ua</code> → <i>Fetches latest browser header</i>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    )
    await callback.message.edit_text(tools_text, parse_mode="HTML", reply_markup=get_back_keyboard())

# --- বটের স্ট্যাটাস ইন্টারফেস ---
@dp.callback_query(F.data == "view_status")
async def view_status(callback: CallbackQuery):
    uptime_seconds = int(time.time() - start_time)
    hours = uptime_seconds // 3600
    minutes = (uptime_seconds % 3600) // 60
    
    status_text = (
        f"📊 {html.bold('ꜱʏꜱᴛᴇᴍ ᴍᴏɴɪᴛᴏʀ ʀᴇᴘᴏʀᴛ')}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🟢 <b>ᴄᴏʀᴇ ᴇɴɢɪɴᴇ:</b> <code>ᴏɴʟɪɴᴇ (ᴀɪᴏɢʀᴀᴍ v3)</code>\n"
        f"⏰ <b>ᴜᴘᴛɪᴍᴇ:</b> <code>{hours}h {minutes}m</code>\n"
        f"🔒 <b>ꜰɪʀᴇwᴀʟʟ:</b> <code>ʙʏᴘᴀꜱꜱ ᴘʀᴏᴛᴇᴄᴛᴇᴅ</code>\n"
        f"⚡ <b>ᴀᴘɪ ꜱᴛᴀᴛᴜꜱ:</b> <code>CONNECTED (v4.0.0)</code>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    )
    await callback.message.edit_text(status_text, parse_mode="HTML", reply_markup=get_back_keyboard())

@dp.callback_query(F.data == "back_main")
async def back_to_main(callback: CallbackQuery):
    await callback.message.edit_text(
        f"👑 {html.bold('ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴄʏʙᴇʀ ᴛᴇᴀᴍ 999 ᴍᴜʟᴛɪ-ꜱᴜɪᴛᴇ')}\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n🔥 <i>The ultimate premium asynchronous multi-purpose toolkit.</i>", 
        parse_mode="HTML", reply_markup=get_main_keyboard()
    )

# --- ১. সিসি জেনারেটর কমান্ড হ্যান্ডলার ---
@dp.message(Command("gen"))
async def gen_handler(message: Message):
    args = message.text.split()
    if len(args) < 2: 
        return await message.reply("❌ <i>ᴜꜱᴀɢᴇ: /gen [bin] [qty_optional]</i>", parse_mode="HTML")
    
    bin_input = args[1]
    qty = int(args[2]) if len(args) > 2 and args[2].isdigit() else 10
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(f"{API_URL}/api/v1/generate", json={"bin_number": bin_input, "quantity": qty}, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "error":
                    return await message.reply(f"❌ <code>{data.get('message')}</code>", parse_mode="HTML")
                
                cards = "\n".join([f"<code>{c}</code>" for c in data["cards"]])
                result = (
                    f"✨ {html.bold('—_💞 ᴄʏʙᴇʀ ᴛᴇᴀᴍ ɢᴇɴ 🦴')}\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"🏷️ <b>ʙɪɴ:</b> <code>{data['bin']}</code> | <b>ǫᴛʏ:</b> <code>{data['quantity']}</code>\n\n"
                    f"{cards}\n\n"
                    f"ℹ️ <b>ɪɴꜰᴏ:</b> <code>{data['scheme']} - {data['type']} | {data['brand']}</code>\n"
                    f"🏛️ <b>ʙᴀɴᴋ:</b> <code>{data['bank']}</code>\n"
                    f"🌍 <b>ᴄᴏᴜɴᴛʀʏ:</b> <code>{data['country_full_name']} {data['country_flag']}</code>\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
                )
                return await message.reply(result, parse_mode="HTML")
        except Exception: pass
    await message.reply("🔌 <i>ᴀᴘɪ ꜱᴇʀᴠᴇʀ ᴏꜰꜰʟɪɴᴇ.</i>", parse_mode="HTML")

# --- ২. কার্ড ভ্যালিডেটর (Luhn) কমান্ড হ্যান্ডলার ---
@dp.message(Command("chk"))
async def chk_handler(message: Message):
    args = message.text.split()
    if len(args) < 2: 
        return await message.reply("❌ <i>ᴜꜱᴀɢᴇ: /chk [card_number]</i>", parse_mode="HTML")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(f"{API_URL}/api/v1/check", json={"card_number": args[1]}, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "error":
                    return await message.reply(f"❌ <code>{data.get('message')}</code>", parse_mode="HTML")
                
                status_emoji = "🟩 ᴠᴀʟɪᴅ" if data["valid"] else "🟥 ɪɴᴠᴀʟɪᴅ (ꜰᴀɪʟᴇᴅ ʟᴜʜɴ)"
                result = (
                    f"🔍 {html.bold('ᴄᴀʀᴅ ᴠᴀʟɪᴅᴀᴛᴏʀ ʀᴇꜱᴜʟᴛ')}\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"💳 <b>ᴄᴀʀᴅ:</b> <code>{data['card']}</code>\n"
                    f"⚡ <b>ꜱᴛᴀᴛᴜꜱ:</b> <b>{status_emoji}</b>\n"
                    f"ℹ️ <b>ɪɴꜰᴏ:</b> <code>{data['scheme']} - {data['type']} - {data['brand']}</code>\n"
                    f"🏛️ <b>ʙᴀɴᴋ:</b> <code>{data['bank']}</code>\n"
                    f"🌍 <b>ᴄᴏᴜɴᴛʀʏ:</b> <code>{data['country_full_name']} {data['country_flag']}</code>\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
                )
                return await message.reply(result, parse_mode="HTML")
        except Exception: pass
    await message.reply("❌ <i>ᴠᴀʟɪᴅᴀᴛᴏʀ ᴇʀʀᴏʀ.</i>", parse_mode="HTML")

# --- ৩. স্ট্রাইপ এসকে চেকার কমান্ড হ্যান্ডলার ---
@dp.message(Command("sk"))
async def sk_handler(message: Message):
    args = message.text.split()
    if len(args) < 2: 
        return await message.reply("❌ <i>ᴜꜱᴀɢᴇ: /sk [sk_key]</i>", parse_mode="HTML")
    
    checking_msg = await message.reply("⏳ <i>ʜᴀɴᴅꜱʜᴀᴋɪɴɢ wɪᴛʜ ꜱᴛʀɪᴘᴇ ᴀᴘɪ...</i>", parse_mode="HTML")
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(f"{API_URL}/api/v1/skcheck", json={"sk_key": args[1]}, timeout=15.0)
            if response.status_code == 200:
                data = response.json()
                if data["status"] == "live":
                    result = (
                        f"🔑 {html.bold('ꜱᴛʀɪᴘᴇ ꜱᴋ ᴋᴇʏ: ʟɪᴠᴇ 🟩')}\n"
                        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                        f"🆔 <b>ᴀᴄᴄᴏᴜɴᴛ ɪᴅ:</b> <code>{data['id']}</code>\n"
                        f"🌍 <b>ᴄᴏᴜᴜɴᴛʀʏ:</b> <code>{data['country']}</code>\n"
                        f"💰 <b>ᴄᴜʀʀᴇɴᴄʏ:</b> <code>{data['currency']}</code>\n"
                        f"⚡ <b>ᴄʜᴀʀɢᴇꜱ ᴇɴᴀʙʟᴇᴅ:</b> <code>{data['charges_enabled']}</code>\n"
                        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
                    )
                else:
                    result = f"❌ {html.bold('ꜱᴛʀɪᴘᴇ ꜱᴋ ᴋᴇʏ: ᴅᴇᴀᴅ 🟥')}\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n💬 <b>ᴍᴇꜱꜱᴀɢᴇ:</b> <code>{data['message']}</code>"
                return await checking_msg.edit_text(result, parse_mode="HTML")
        except Exception: pass
    await checking_msg.edit_text("❌ <i>ꜱᴋ ᴄʜᴇᴄᴋᴇʀ Gateway Timeout.</i>", parse_mode="HTML")

# --- ৪. ডাইনামিক বিন জেনারেটর কমান্ড হ্যান্ডলার ---
@dp.message(Command("bingen"))
async def bingen_handler(message: Message):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{API_URL}/api/v1/bingen", timeout=5.0)
            if response.status_code == 200:
                data = response.json()
                result = (
                    f"🎲 {html.bold('ᴘʀᴇᴍɪᴜᴍ ʙɪɴ ɢᴇɴᴇʀᴀᴛᴇᴅ')}\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"🏷️ <b>ʙɪɴ:</b> <code>{data['bin']}</code>\n"
                    f"ℹ️ <b>ɪɴꜰᴏ:</b> <code>{data['scheme']} - {data['type']} | {data['brand']}</code>\n"
                    f"🏛️ <b>ʙᴀɴᴋ:</b> <code>{data['bank']}</code>\n"
                    f"🌍 <b>ᴄᴏᴜɴᴛʀʏ:</b> <code>{data['country_full_name']} {data['country_flag']}</code>\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"👉 <i>Quick Gen:</i> <code>/gen {data['bin']} 10</code>"
                )
                return await message.reply(result, parse_mode="HTML")
        except Exception: pass
    await message.reply("❌ <i>ᴇʀʀᴏʀ ɢᴇɴᴇʀᴀᴛɪɴɢ ʙɪɴ.</i>", parse_mode="HTML")

# --- ৫. গ্লোবাল ফেক অ্যাড্রেস জেনারেটর ---
@dp.message(Command("fake"))
async def fake_handler(message: Message):
    args = message.text.split()
    country = args[1] if len(args) > 1 else "us"
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{API_URL}/api/v1/fakeaddress/{country}", timeout=5.0)
            if response.status_code == 200:
                data = response.json()
                result = (
                    f"🏠 {html.bold('—_💞 ᴄʏʙᴇʀ ᴛᴇᴀᴍ ꜰᴀᴋᴇ ᴀᴅᴅʀᴇꜱꜱ 🦴')}\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"👤 <b>ꜰᴜʟʟ ɴᴀᴍᴇ:</b> <code>{data['name']}</code>\n"
                    f"📌 <b>ꜱᴛʀᴇᴇᴛ:</b> <code>{data['street']}</code>\n"
                    f"City: <code>{data['city']}</code> | State: <code>{data['state']}</code>\n"
                    f"📮 <b>ᴢɪᴘᴄᴏᴅᴇ:</b> <code>{data['zip_code']}</code>\n"
                    f"📞 <b>ᴘʜᴏɴᴇ:</b> <code>{data['phone']}</code>\n"
                    f"🌍 <b>ᴄᴏᴜɴᴛʀʏ:</b> <code>{data['country_name']} {data['country_flag']}</code>\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
                )
                return await message.reply(result, parse_mode="HTML")
        except Exception: pass
    await message.reply("❌ <i>ꜰᴀᴋᴇ ᴀᴅᴅʀᴇꜱꜱ ᴇɴɢɪɴᴇ ᴇʀʀᴏʀ.</i>", parse_mode="HTML")

# --- ৬. পাসওয়ার্ড সাইবার সিকিউরিটি অ্যানালাইজার ---
@dp.message(Command("analyze"))
async def analyze_handler(message: Message):
    args = message.text.split()
    if len(args) < 2: 
        return await message.reply("❌ <i>ᴜꜱᴀɢᴇ: /analyze [password]</i>", parse_mode="HTML")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(f"{API_URL}/api/v1/analyze-password", json={"password": args[1]}, timeout=5.0)
            if response.status_code == 200:
                data = response.json()
                result = (
                    f"🛡️ {html.bold('ᴘᴀꜱꜱwᴏʀᴅ ꜱᴇᴄᴜʀɪᴛʏ ᴀɴᴀʟʏꜱɪꜱ')}\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"📊 <b>ꜱᴄᴏʀᴇ:</b> <code>{data['score']}</code>\n"
                    f"⚡ <b>ꜱᴛʀᴇɴɢᴛʜ:</b> <b>{data['strength']}</b>\n"
                    f"⏱️ <b>ʜᴀᴄᴋ ᴛɪᴍᴇ:</b> <code>{data['hack_time']}</code>\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
                )
                if "warning" in data:
                    result += f"\n⚠️ <i>ᴡᴀʀɴɪɴɢ: {data['warning']}</i>"
                return await message.reply(result, parse_mode="HTML")
        except Exception: pass
    await message.reply("❌ <i>ᴀɴᴀʟʏᴢᴇʀ ᴇʀʀᴏʀ.</i>", parse_mode="HTML")

# --- ৭. প্রক্সি পিং ভ্যালিডেটর ---
@dp.message(Command("proxy"))
async def proxy_handler(message: Message):
    args = message.text.split()
    if len(args) < 2: 
        return await message.reply("❌ <i>ᴜꜱᴀɢᴇ: /proxy [host:port]</i>", parse_mode="HTML")
    
    pr_msg = await message.reply("📡 <i>ᴛᴇꜱᴛɪɴɢ ᴘʀᴏxʏ ʜᴀɴᴅꜱʜᴀᴋᴇ...</i>", parse_mode="HTML")
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(f"{API_URL}/api/v1/proxycheck", json={"proxy_string": args[1]}, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                if data["status"] == "live":
                    result = f"🟩 {html.bold('ᴘʀᴏxʏ ᴀʟɪᴠᴇ')}\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n⚡ <b>ᴘɪɴɢ ʟᴀᴛᴇɴᴄʏ:</b> <code>{data['ping']}</code>"
                else:
                    result = f"🟥 {html.bold('ᴘʀᴏxʏ ᴅᴇᴀᴅ')}\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n❌ <b>ꜱᴛᴀᴛᴜꜱ:</b> <code>ᴛɪᴍᴇ0ᴜᴛ / ʀᴇꜰᴜꜱᴇᴅ</code>"
                return await pr_msg.edit_text(result, parse_mode="HTML")
        except Exception: pass
    await pr_msg.edit_text("❌ <i>ᴄʜᴇᴄᴋᴇʀ Gateway Error.</i>", parse_mode="HTML")

# --- ৮. ইউআরএল শর্টনার ---
@dp.message(Command("short"))
async def short_handler(message: Message):
    args = message.text.split()
    if len(args) < 2: 
        return await message.reply("❌ <i>ᴜꜱᴀɢᴇ: /short [url]</i>", parse_mode="HTML")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{API_URL}/api/v1/shorten?url={args[1]}", timeout=8.0)
            if response.status_code == 200:
                data = response.json()
                if data["status"] == "success":
                    return await message.reply(f"🔗 {html.bold('ꜱʜᴏʀᴛ ᴜʀʟ ɢᴇɴᴇʀᴀᴛᴇᴅ')}\n\n<code>{data['short_url']}</code>", parse_mode="HTML")
        except Exception: pass
    await message.reply("❌ <i>ᴜʀʟ ꜱʜᴏʀᴛᴇɴᴇʀ ꜰᴀɪʟᴇᴅ.</i>", parse_mode="HTML")

# --- ৯. ইউজার-এজেন্ট জেনারেটর ---
@dp.message(Command("ua"))
async def ua_handler(message: Message):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{API_URL}/api/v1/useragent", timeout=5.0)
            if response.status_code == 200:
                data = response.json()
                return await message.reply(f"📱 {html.bold('ʟᴀᴛᴇꜱᴛ ᴜꜱᴇʀ-ᴀɢᴇɴᴛ')} <code>(ᴄʟɪᴄᴋ ᴛᴏ ᴄᴏᴘʏ)</code>\n\n<code>{data['user_agent']}</code>", parse_mode="HTML")
        except Exception: pass
    await message.reply("❌ <i>ᴇʀʀᴏʀ ꜰᴇᴛᴄʜɪɴɢ ᴜꜱᴇʀ-ᴀɢᴇɴᴛ.</i>", parse_mode="HTML")


async def main():
    print("🤖 VIP Cyber Multi-Tool Bot Engine Started Successfully...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
