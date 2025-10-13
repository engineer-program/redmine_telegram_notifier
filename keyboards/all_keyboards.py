from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from create_bot import admins


def main_kb(user_telegram_id: int):
    kb_list = [
        [KeyboardButton(text='🗿 Что ты умеешь?')]
    ]
    if user_telegram_id in admins:
        kb_list.extend([
            [KeyboardButton(text='🧐 Следить за новыми пользователями Redmine')],
            [KeyboardButton(text='👀 Посмотреть новых пользователей Redmine')]
            ])
    keyboard = ReplyKeyboardMarkup(keyboard=kb_list, resize_keyboard=True, one_time_keyboard=True)
    return keyboard

def view_new_users_by_days_kb():
    kb_list = [
        [KeyboardButton(text='за последние сутки')],
        [KeyboardButton(text='за последние 2 суток')],
        [KeyboardButton(text='за последнюю неделю')],
        [KeyboardButton(text='за последние 30 дней')]
        ]
    keyboard = ReplyKeyboardMarkup(keyboard=kb_list, resize_keyboard=True, one_time_keyboard=True)
    return keyboard
