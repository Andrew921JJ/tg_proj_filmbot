from aiogram.types import (
    ReplyKeyboardMarkup, 
    KeyboardButton, 
    InlineKeyboardMarkup, 
    InlineKeyboardButton
)

# Основное меню (Reply клавиатура)
main = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Каталог')],
        [KeyboardButton(text='По Жанрам')],
        [KeyboardButton(text='По Рейтингу')],
        [KeyboardButton(text='Избранные')]  
    ],
    resize_keyboard=True, 
    input_field_placeholder='Выберите пункт меню'  
)

# Клавиатура каталога (Inline клавиатура)
catalog = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Комедии', callback_data='comedy')],  # InlineKeyboardButton, не Markup
        [InlineKeyboardButton(text='Хоррор', callback_data='horror')],
        [InlineKeyboardButton(text='Триллеры', callback_data='thriller')],  # Исправил опечатки
        [InlineKeyboardButton(text='Детективы', callback_data='detective')]
    ]
)