{\rtf1\ansi\ansicpg1252\cocoartf2865
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 from aiogram import Bot, Dispatcher, types\
from aiogram.utils import executor\
import os\
\
TOKEN = os.getenv("TOKEN")  # \uc0\u1090 \u1086 \u1082 \u1077 \u1085  \u1087 \u1086 \u1076 \u1090 \u1103 \u1085 \u1077 \u1090 \u1089 \u1103  \u1080 \u1079  \u1087 \u1077 \u1088 \u1077 \u1084 \u1077 \u1085 \u1085 \u1099 \u1093  \u1086 \u1082 \u1088 \u1091 \u1078 \u1077 \u1085 \u1080 \u1103 \
\
bot = Bot(token=TOKEN)\
dp = Dispatcher(bot)\
\
@dp.message_handler(commands=['start'])\
async def start(message: types.Message):\
    await message.answer("\uc0\u1042 \u1072 \u1096  \u1079 \u1072 \u1087 \u1088 \u1086 \u1089 ?")\
\
@dp.message_handler()\
async def handle_answer(message: types.Message):\
    user_id = message.from_user.id\
    text = message.text\
\
    print(f"\uc0\u1047 \u1072 \u1087 \u1088 \u1086 \u1089  \u1086 \u1090  \{user_id\}: \{text\}")\
\
    await message.answer("\uc0\u1055 \u1088 \u1080 \u1085 \u1103 \u1090 \u1086 . \u1071  \u1074 \u1077 \u1088 \u1085 \u1091 \u1089 \u1100  \u1089  \u1086 \u1090 \u1074 \u1077 \u1090 \u1086 \u1084  \u1087 \u1086 \u1079 \u1078 \u1077 .")\
\
if __name__ == "__main__":\
    executor.start_polling(dp, skip_updates=True)\
}