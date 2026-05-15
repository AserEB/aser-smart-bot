import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from bot.handlers.downloader import router as downloader_router

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

dp.include_router(downloader_router)


async def main():
    print("AserSmartBot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
