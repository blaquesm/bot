from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from texts.greetings import MAIN_GREETING
from keyboards.main_menu import get_main_menu

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(MAIN_GREETING, reply_markup=get_main_menu(), parse_mode="HTML")