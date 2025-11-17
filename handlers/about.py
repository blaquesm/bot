from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from keyboards.main_menu import get_main_menu
from keyboards.about_menu import get_about_menu
import logging
from aiogram.types import FSInputFile

logger = logging.getLogger(__name__)
router = Router()

@router.callback_query(F.data == "about_trainer")
async def about_trainer(callback: CallbackQuery):
    await callback.answer()
    text = (
        "🧑‍🏫 Расскажу немного о себе!\n\n"
        "Я — сертифицированный тренер по единоборствам с многолетним опытом.\n"
        "Помогаю людям укреплять здоровье, развивать выносливость и уверенность через тренировки — "
        "в зале и дома, с нуля или на продвинутом уровне."
    )
    await callback.message.edit_text(text, reply_markup=get_about_menu())

@router.callback_query(F.data == "back_to_main")
async def back_to_main(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text("Что вас интересует?", reply_markup=get_main_menu())

@router.callback_query(F.data == "download_cv")
async def send_cv(callback: CallbackQuery):
    await callback.answer()
    try:
        document = FSInputFile("resources/coach.pdf")
        await callback.message.answer_document(
            document=document,
            caption="📄 Вот моё резюме. Надеюсь, вам будет интересно!"
        )

    except TelegramBadRequest as e:
        if "file not found" in str(e):
            await callback.message.answer(
                "⚠️ Резюме временно недоступно. Свяжитесь с тренером напрямую."
            )
        logger.error(f"❌ Ошибка отправки CV: {e}")
    except Exception as e:
        logger.error(f"❌ Неизвестная ошибка: {e}")
        await callback.message.answer("⚠️ Не удалось отправить файл.")