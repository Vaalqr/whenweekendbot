import asyncio
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command

API_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


def time_to_friday():
    now = datetime.now()
    # Friday is weekday 4 (Monday=0)
    days_ahead = 4 - now.weekday()
    if days_ahead < 0:
        days_ahead += 7
    target = (now + timedelta(days=days_ahead)).replace(hour=17, minute=30, second=0, microsecond=0)
    # If today is Friday but past 17:30 — jump to next week
    if now.weekday() == 4 and now > target:
        target += timedelta(days=7)
    delta = target - now
    return delta


@dp.message(Command("start"))
async def start(message: types.Message):
    keyboard = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="КОЛИ ВИХІДНІ??")]], resize_keyboard=True)
    await message.answer("Привіт! Натисни кнопку нижче.", reply_markup=keyboard)


@dp.message()
async def answer_time(message: types.Message):
    text = message.text.lower().strip()

    if "коли вихідні" in text or "скільки залишилось до вихідних" in text:
        delta = time_to_friday()
        days = delta.days
        hours, remainder = divmod(delta.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        msg = (
            f"До найближчої п'ятниці 17:30 залишилось: "
            f"{days} днів, {hours} годин, {minutes} хвилин, {seconds} секунд."
        )
        await message.answer(msg)
    else:
        await message.answer("Напиши: Скільки залишилось до вихідних?")


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
