import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    TRAINER_CHAT_ID = int(os.getenv("TRAINER_CHAT_ID"))

    if not BOT_TOKEN or not TRAINER_CHAT_ID:
        raise ValueError("❌ BOT_TOKEN или TRAINER_CHAT_ID не заданы в .env!")