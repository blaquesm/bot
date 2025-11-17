from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def get_about_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📄 Скачать резюме (PDF)", callback_data="download_cv")],
        [InlineKeyboardButton(text="🎥 Посмотреть видео", url="https://youtube.com/@yourchannel")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="back_to_main")]
    ])