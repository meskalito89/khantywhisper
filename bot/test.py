import asyncio
import os
import random
import uuid
from pdb import set_trace

from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import (
    ForceReply,
    FSInputFile,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)


def save_record(record_id, user_id, sentence, file_path):
    print("record is saved")


TELEGRAM_TOKEN = ""
sentences = [
    "sentance1",
    "sentantce2",
    "sentence3",
    "sentence4",
    "sentence5",
    "sentences6",
]
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

user_context = {}


@dp.message(F.text == "/next")
async def start(message: type.Message):
    sentence = random.choice(sentences)
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💬 Reply to this", callback_data="trigger_reply"
                )
            ]
        ]
    )
    user_context[message.from_user.id] = sentence
    await message.answer(sentence, replay_markup=keyboard)


@dp.message(F.voice)
async def handle_voice(message: type.Message):
    set_trace()
    user_id = message.from_user.id
    if user_id not in user_context:
        await message.answer("for start write /start")
        return
    sentence = user_context[user_id]

    file_id = message.voice.file_id
    file = await bot.get_file(file_id)
    record_id = str(uuid.uuid4())
    file_path = f"voices/{record_id}.ogg"
    os.makedirs("voices", exist_ok=True)

    await bot.download_file(file.file_path, destination=file_path)
    #    save_record(
    #            record_id = record_id,
    #            user_id = user_id,
    #            sentence = sentence,
    #            audio_path = file_path
    #            )

    await message.answer("record ok. Answer next message")
    new_sentence = random.choice(sentences)
    user_context[user_id] = new_sentence
    await message.answer(new_sentence)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
