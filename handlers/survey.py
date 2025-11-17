import re
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from states.survey import SurveyStates
from texts.greetings import ASK_NAME, WELCOME_BY_NAME, SURVEY_COMPLETE
from texts.questions import Q1, Q2, Q3, Q4, Q5
from keyboards.main_menu import get_main_menu
from services.report import send_report_to_trainer
from config import Config

router = Router()


@router.callback_query(F.data == "start_survey")
async def start_survey(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(ASK_NAME)
    await state.set_state(SurveyStates.q0_name)


@router.message(SurveyStates.q0_name)
async def handle_name(message: Message, state: FSMContext):
    full_name = message.text.strip()
    if not re.match(r"^[а-яА-ЯёЁa-zA-Z]{2,}(?:\s+[а-яА-ЯёЁa-zA-Z]{2,})+$", full_name):
        await message.answer(
            "❌ Пожалуйста, введите имя и фамилию через пробел.\n"
            "Например: *Анна Иванова* или *Alex Johnson*."
        )
        return
    await state.update_data(full_name=full_name)
    await message.answer(
        WELCOME_BY_NAME.format(name=full_name),
        parse_mode="HTML"
    )
    await message.answer(Q1)
    await state.set_state(SurveyStates.q1_experience)


@router.message(SurveyStates.q1_experience)
async def handle_q1(message: Message, state: FSMContext):
    await state.update_data(q1=message.text)
    await message.answer(Q2)
    await state.set_state(SurveyStates.q2_restrictions)


@router.message(SurveyStates.q2_restrictions)
async def handle_q2(message: Message, state: FSMContext):
    await state.update_data(q2=message.text)
    await message.answer(Q3)
    await state.set_state(SurveyStates.q3_goals)


@router.message(SurveyStates.q3_goals)
async def handle_q3(message: Message, state: FSMContext):
    await state.update_data(q3=message.text)
    await message.answer(Q4)
    await state.set_state(SurveyStates.q4_schedule)


@router.message(SurveyStates.q4_schedule)
async def handle_q4(message: Message, state: FSMContext):
    await state.update_data(q4=message.text)
    await message.answer(Q5)
    await state.set_state(SurveyStates.q5_wishes)


@router.message(SurveyStates.q5_wishes)
async def handle_q5(message: Message, state: FSMContext):
    await state.update_data(q5=message.text)
    data = await state.get_data()
    full_name = data.get("full_name", "Не указано")

    await message.answer(
        SURVEY_COMPLETE.format(name=full_name),
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )

    try:
        await send_report_to_trainer(
            bot=message.bot,
            trainer_chat_id=Config.TRAINER_CHAT_ID,
            user=message.from_user,
            data=data,
            message_date=message.date
        )
    except Exception as e:
        await message.answer("⚠️ Тренер скоро получит ваши данные.")

    await state.clear()