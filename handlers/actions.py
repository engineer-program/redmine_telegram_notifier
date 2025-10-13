from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from actions import view_new_users_by_days_kb


action_router = Router()

@action_router.message(Command('Следить за новыми пользователями Redmine'))
async def cmd_follow_new_users_rm(message: Message):
    await message.answer('Теперь вы будете получать уведомления о новых пользователях каждый день')

@action_router.message(Command('Посмотреть новых пользователей Redmine'))
async def cmd_get_new_users_rm(message: Message):
    await message.answer('Привет! Я информационный помощник ТКЗ',
                         reply_markup=view_new_users_by_days_kb())
# @start_router.message(Command('start_2'))
# async def cmd_start_2(message: Message):
#     await message.answer('Запуск сообщения по команде /start_2 используя фильтр Command()')

# @start_router.message(F.text == '/start_3')
# async def cmd_start_3(message: Message):
#     await message.answer('Запуск сообщения по команде /start_3 используя магический фильтр F.text!')