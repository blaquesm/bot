from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def get_about_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📄 Скачать визитку (PDF)", callback_data="download_cv")],
        [InlineKeyboardButton(text="🎥 Посмотреть видео inst", url="https://www.instagram.com/dm1triy_shulgin?igsh=MXBtY2l5NmFtYm81NA%3D%3D&utm_source=qr")],
        [InlineKeyboardButton(text="🎥 Посмотреть видео Vk",
                              url="https://vk.com/mmadmitriy?from=groups")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="back_to_main")]
    ])