import sqlite3
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor
import asyncio

API_TOKEN = 'YOUR_BOT_TOKEN'
ADMIN_ID = 123456789  # твой Telegram ID

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# --- DATABASE SETUP ---
conn = sqlite3.connect('bot_data.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    input_data TEXT,
    status TEXT,
    result_data TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')
conn.commit()

# --- CLIENT HANDLER ---
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Привет! Введи свои данные:")

@dp.message_handler(lambda message: message.text and message.from_user.id != ADMIN_ID)
async def receive_data(message: types.Message):
    cursor.execute('INSERT INTO requests (user_id, input_data, status) VALUES (?, ?, ?)',
                   (message.from_user.id, message.text, 'new'))
    conn.commit()
    await message.answer("Данные приняты! Ожидайте обработку.")
    await bot.send_message(ADMIN_ID, f"Новая заявка от {message.from_user.id}:\n{message.text}")

# --- ADMIN HANDLER ---
@dp.message_handler(lambda message: message.from_user.id == ADMIN_ID, commands=['list'])
async def list_requests(message: types.Message):
    cursor.execute('SELECT id, user_id, input_data, status FROM requests WHERE status="new"')
    rows = cursor.fetchall()
    if not rows:
        await message.answer("Нет новых заявок.")
        return
    for row in rows:
        await message.answer(f"ID: {row[0]}\nUser: {row[1]}\nData: {row[2]}\nStatus: {row[3]}")

@dp.message_handler(lambda message: message.from_user.id == ADMIN_ID, commands=['send'])
async def send_result(message: types.Message):
    # Ожидаем формат: /send <request_id> <result_text>
    try:
        parts = message.text.split(' ', 2)
        request_id = int(parts[1])
        result_text = parts[2]
    except Exception:
        await message.answer("Используй формат: /send <id> <результат>")
        return

    cursor.execute('SELECT user_id FROM requests WHERE id=?', (request_id,))
    row = cursor.fetchone()
    if not row:
        await message.answer("Заявка не найдена.")
        return

    user_id = row[0]
    await bot.send_message(user_id, f"Ваш результат: {result_text}")
    cursor.execute('UPDATE requests SET result_data=?, status="done", updated_at=CURRENT_TIMESTAMP WHERE id=?',
                   (result_text, request_id))
    conn.commit()
    await message.answer("Результат отправлен клиенту.")

# --- RUN ---
if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
