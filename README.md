# 🥋 Бот для тренера по ММА

## ✅ Что умеет
- Проводит опрос нового клиента (6 вопросов)
- Отправляет отчёт тренеру (Telegram ID из `.env`)
- Отдаёт визитку и резюме (PDF из `resources/`)

## 📁 Структура
main.py
config.py
handlers/
├── start.py # /start
├── survey.py # FSM-опрос
└── about.py # О тренере, CV
keyboards/
states/
texts/
services/
resources/
└── couch.pdf


## ⚙️ Запуск
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # и внеси BOT_TOKEN, TRAINER_CHAT_ID
python main.py