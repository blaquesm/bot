import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.methods import DeleteWebhook

from config import Config
from handlers.start import router as start_router
from handlers.survey import router as survey_router
from handlers.about import router as about_router

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=Config.BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(survey_router)
    dp.include_router(about_router)

    await bot(DeleteWebhook(drop_pending_updates=True))
    logging.info("🚀 Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())