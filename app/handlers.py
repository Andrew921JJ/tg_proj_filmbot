from aiogram import F , Router
from aiogram.types import Message, CallbackQuery  
from aiogram.filters import CommandStart,Command


import  app.keyboards as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Привет' , reply_markup=kb.main)
    await message.reply('Я помогу вам выбрать фильм')


@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('Вы нажали на кнопку help')


@router.message(Command('info'))
async def cmd_info(message: Message):
    await message.reply('📡 Информация о боте 📡: Этот бот был создан в как проект')


@router.message(F.text == 'Каталог')
async def catalog(message: Message):
    await message.answer('Выберети категорию фильма' , reply_markup=kb.catalog)
    
@router.callback_query(F.data == 'comedy')
async def comedy(callback: CallbackQuery):
    await callback.answer('Вы выбрали категорию')
    await callback.message.answer('Вы выбрали категорию комедий.')

@router.callback_query(F.data == 'horror')
async def horror (callback: CallbackQuery):
    await callback.answer('Вы выбрали категорию')
    await callback.message.answer('Вы выбрали категорию ужасов.')


@router.callback_query(F.data == 'detective')
async def horror (callback: CallbackQuery):
    await callback.answer('Вы выбрали категорию')
    await callback.message.answer('Вы выбрали категорию детективы.')


@router.callback_query(F.data == 'thriller')
async def horror (callback: CallbackQuery):
    await callback.answer('Вы выбрали категорию')
    await callback.message.answer('Вы выбрали категорию триллеров.')