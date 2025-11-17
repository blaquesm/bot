from aiogram import Bot
from aiogram.types import User
import logging

logger = logging.getLogger(__name__)

async def send_report_to_trainer(
    bot: Bot,
    trainer_chat_id: int,
    user: User,
    data: dict,
    message_date
):
    full_name = data.get("full_name", "Не указано")
    report = (
        f"📩 Новый клиент!\n"
        f"👤 <b>{full_name}</b> | @{user.username or '—'} (ID: {user.id})\n"
        f"📅 {message_date.strftime('%d.%m.%Y %H:%M')}\n"
        f"──────────────────\n"
        f"1️⃣ Опыт: {data.get('q1', '—')}\n"
        f"2️⃣ Противопоказания: {data.get('q2', '—')}\n"
        f"3️⃣ Цели: {data.get('q3', '—')}\n"
        f"4️⃣ Время: {data.get('q4', '—')}\n"
        f"5️⃣ Пожелания: {data.get('q5', '—')}\n"
        f"──────────────────\n"
        f"✅ Опрос завершён!"
    )
    await bot.send_message(trainer_chat_id, report, parse_mode="HTML")
    logger.info("✅ Отчёт отправлен тренеру")