from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.utils.chat_action import ChatActionSender
import asyncio
from keyboards.all_keyboards import main_kb, view_new_users_by_days_kb
from create_bot import bot
from utils.redmine_api import redmine_bot

start_router = Router()

@start_router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Привет! Я информационный помощник ТКЗ',
                         reply_markup=main_kb(message.from_user.id))
    print(message.from_user.id, message.from_user.full_name)

@start_router.message(F.text == '🗿 Что ты умеешь?')
async def cmd_what_you_can(message: Message):
    await message.answer('Я могу давать полезную информацию, но пока я в разработке.. 🙃',
                         reply_markup=main_kb(message.from_user.id))
    print(message.from_user.id, message.from_user.full_name)

@start_router.message(F.text == '🧐 Следить за новыми пользователями Redmine')
async def cmd_follow_new_users_rm(message: Message):
    await message.answer('Функция в разработке..') # 'Теперь вы будете получать уведомления о новых пользователях Redmine каждый день🎉'

# async def daily_mailling_new_users_rm():
#     text = 'Ежедневная рассылка информации о новых пользователях Redmine:\n'
#     text += redmine_bot.get_new_users_for_notification()
#     for teleg_user_id in mailling_users_list:
#         await bot.send_message(chat_id=teleg_user_id, text=text)

@start_router.message(F.text == '👀 Посмотреть новых пользователей Redmine')
async def cmd_get_new_users_rm(message: Message):
    await message.answer('Выбери за какой период хочешь посмотреть новых пользователей Redmine:',
                         reply_markup=view_new_users_by_days_kb())
    print(message.from_user.id, message.from_user.full_name)
    
@start_router.message(F.text == 'за последние сутки')
async def cmd_get_new_users_rm(message: Message):
    async with ChatActionSender(bot=bot, chat_id=message.from_user.id, action="typing"):
        await asyncio.sleep(1)
        await message.answer(redmine_bot.get_new_users_for_notification(1),
                         reply_markup=main_kb(message.from_user.id))
    
@start_router.message(F.text == 'за последние 2 суток')
async def cmd_get_new_users_rm(message: Message):
    async with ChatActionSender(bot=bot, chat_id=message.from_user.id, action="typing"):
        await asyncio.sleep(1)
        await message.answer(redmine_bot.get_new_users_for_notification(2),
                             reply_markup=main_kb(message.from_user.id))

@start_router.message(F.text == 'за последнюю неделю')
async def cmd_get_new_users_rm(message: Message):
    async with ChatActionSender(bot=bot, chat_id=message.from_user.id, action="typing"):
        await asyncio.sleep(1)
        await message.answer(redmine_bot.get_new_users_for_notification(7),
                            reply_markup=main_kb(message.from_user.id))

@start_router.message(F.text == 'за последние 30 дней')
async def cmd_get_new_users_rm(message: Message):
    async with ChatActionSender(bot=bot, chat_id=message.from_user.id, action="typing"):
        await asyncio.sleep(1)
        await message.answer(redmine_bot.get_new_users_for_notification(31),
                            reply_markup=main_kb(message.from_user.id))

# @start_router.message(F.text == '/start_3')
# async def cmd_start_3(message: Message):
#     await message.answer('Запуск сообщения по команде /start_3 используя магический фильтр F.text!')
