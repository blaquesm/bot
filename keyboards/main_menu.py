from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def get_main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📌 Начать опрос", callback_data="start_survey")],
        [InlineKeyboardButton(text="👤 О тренере", callback_data="about_trainer")]
    ])