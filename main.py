import os
import logging
import sys
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    logger.error("BOT_TOKEN is not set. Please set the BOT_TOKEN environment variable and restart the bot.")
    sys.exit(1)

ADMIN_ID = None
_admin = os.getenv("ADMIN_ID")
if _admin:
    try:
        ADMIN_ID = int(_admin)
    except ValueError:
        logger.warning("ADMIN_ID '%s' is not a valid integer. Admin commands will be disabled.", _admin)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("👋 Привет! Я VPN-бот. Напиши /vpn")

@dp.message(Command("vpn"))
async def vpn(message: types.Message):
    await message.answer("🔑 Твой тестовый ключ: wg://demo-key")

@dp.message(Command("admin"))
async def admin(message: types.Message):
    try:
        user_id = message.from_user.id
    except Exception:
        await message.answer("⛔ Не удалось получить ID пользователя.")
        return

    if ADMIN_ID is None:
        await message.answer("⚠️ Админ не настроен.")
        return

    if user_id == ADMIN_ID:
        await message.answer("✅ Ты админ!")
    else:
        await message.answer("⛔ Доступ запрещён")

async def main():
    logger.info("🤖 Бот запускается...")
    try:
        await dp.start_polling(bot)
    finally:
        # Закрываем сессию бота корректно
        try:
            await bot.session.close()
        except Exception:
            pass
        logger.info("Бот остановлен.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Завершение по сигналу пользователя")
