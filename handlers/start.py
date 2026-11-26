from pathlib import Path
from aiogram import Router, F
from aiogram.filters import Command, callback_data
from handlers.orders import cursik
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from aiogram.types import FSInputFile
from aiogram.types import Message

router = Router()
FALLBACK = "📈"

BASE_DIR = Path(__file__).resolve().parent.parent  # папка bottgbaf
IMG_DIR = BASE_DIR / "images"

INFO_PHOTO = FSInputFile(IMG_DIR / "info1.jpeg")
FIRST_STEP = FSInputFile(IMG_DIR / "step1.jpeg")
SECOND_STEP = FSInputFile(IMG_DIR / "66.png")
THIRD_STEP = FSInputFile(IMG_DIR / "11.png")
FOURTH_STEP = FSInputFile(IMG_DIR / "22.png")
FIFTH_STEP = FSInputFile(IMG_DIR / "33.png")
SIX_STEP = FSInputFile(IMG_DIR / "44.png")
SEVENTH_STEP = FSInputFile(IMG_DIR / "55.png")
EIGHTH_STEP = FSInputFile(IMG_DIR / "66.png")


MONEY = "5370852450414644361"
HELP = "5238025132177369293"
START = "5303479226882603449"
POZER = "5278751923338490157"
LOKL = "5402498632739996967"
BARBOS = "5251203410396458957"
NEKTO = "5208615751639903398"
FINAL = "5228991918305726190"
THE_LAST_OF_US = "5303214794336125778"

BUFF_STEPS = [
    (FIRST_STEP, "Введите название сайта BUFF в поиске браузера."),
    (THIRD_STEP, "Если у вас российский номер, выберите в списке «Russian Federation +7».\n Введите номер телефона и следуйте подсказкам BUFF для подтверждения."),
    (FOURTH_STEP, "В окне «Руководство» нажмите синюю кнопку «Подключить Steam».\nПодтвердите привязку своего аккаунта и следуйте подсказкам BUFF по настройке ссылки для обмена."),
    (FIFTH_STEP,"Чтобы найти скин, нажмите «Рынок» в верхнем меню."),
    (SIX_STEP,"Введите название скина в поле «Поиск» справа от фильтров. Нажмите синюю кнопку «Поиск» и откройте карточку нужного предмета."),
    (SEVENTH_STEP, "Сравните цены и износ предметов. Для покупки нажмите «Купить» в строке выбранного предложения. На примере это вторая строка за ¥2038."),
    (EIGHTH_STEP, "Если в высветившемся диалогом окне имеется возможность оплатить с помощью Alipay , то тогда этот предмет можно купить. \n Эту цену вам необходимо ввести в калькулятор в нашем боте , чтобы узнать его итоговую стоимость"),


]


def reply_keyoard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Калькулятор цены")],
            [KeyboardButton(text= "Курс юаня"), KeyboardButton(text="Помощь")],
            [KeyboardButton(text="Отзывы"), KeyboardButton(text="О нас")],
            [KeyboardButton(text="Инструкция по регистрации на BUFF")],
        ],
        resize_keyboard=True,
    )
    return keyboard

def get_main_inline_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text = "Для перехода в основное меню нажмите", callback_data = "info_more")],
        ]
    )
    return keyboard

    #def get_main_step1():
    #inline_keyboard=[
#                [InlineKeyboardButton(text="Следующий шаг", callback_data="step1")],
#            ]
#        )
#        return keyboard
 #
@router.callback_query(F.data == "info_more")
async def proccess_more_info(callback: CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await start(callback.message)


#@router.callback_query(F.data == "step1")
#async def proccess_step1(callback: CallbackQuery):
 #   await callback.answer()
  #  await callback.message.delete()
   # await start(callback.message)



@router.message(Command("start"))
@router.message(F.text.lower() == "о нас")
async def start(message):
    await message.answer(

        f"<tg-emoji emoji-id=\"{LOKL}\">{FALLBACK}</tg-emoji> \n"
        f"Здравствуйте, это бот для оформления заказа в сервисе PRO100\n"
        "\nМы занимаемся выкупом предметов с китайской площадки BUFF\n"
        "\nРаботаем с самой низкой комиссией на рынке\n"
        "\n"
        "\n"
        "Если у вас остались вопросы:\n" 
                         "1)В случае проблем с работой бота:\n"
                          "@etiimena\n"
        "\n"
                          "2)По оформлению заказа:\n"
                          "@dnlqa"
        "\n\n /help - для помощи",
        reply_markup = reply_keyoard(),

    )
@router.message(Command("help"))
@router.message(F.text.lower() == "помощь")
async def help(message):
    await message.answer("Список доступных команд:\n"
                         f"\n<tg-emoji emoji-id=\"{START}\">{FALLBACK}</tg-emoji> /start - о нас\n"
                         f"\n<tg-emoji emoji-id=\"{BARBOS}\">{FALLBACK}</tg-emoji> /info - о нашей работе\n"
                         f"\n<tg-emoji emoji-id=\"{NEKTO}\">{FALLBACK}</tg-emoji> /contacts - наши контакты\n"
                         f"\n<tg-emoji emoji-id=\"{MONEY}\">{FALLBACK}</tg-emoji> /exchange - официальный курс юаня к рублю\n"
                         f"\n<tg-emoji emoji-id=\"{HELP}\">{FALLBACK}</tg-emoji> /help - открыть меню доступных комманд\n"
                         f"\n<tg-emoji emoji-id=\"{THE_LAST_OF_US}\">{FALLBACK}</tg-emoji> /help - открыть меню доступных комманд\n")

@router.message(Command("exchange"))
@router.message(F.text.lower() == "курс юаня")
async def curs(message):
    rate = await cursik()
    await message.answer(f"<tg-emoji emoji-id=\"{POZER}\">{FALLBACK}</tg-emoji> Курс: {rate:.2f} ₽ за 1 CNY\n")

@router.message(Command("info"))
@router.message(F.text.lower() == "отзывы")
async def otzivi(message):
    await message.answer_photo(
        photo = INFO_PHOTO,
        caption = f"<tg-emoji emoji-id=\"{FINAL}\">{FALLBACK}</tg-emoji>"
            "Можете узнать о нашей работе, прочитав отзывы клиентов по ссылке:\n\n https://t.me/+ZAZWpemKLIY0YzAy"
    )



@router.message(Command("contacts"))
@router.message(F.text.lower() == "контакты")
async def contacts(message):
    await message.answer("Если у вас остались вопросы:\n" 
                         "1)В случае проблем с работой бота:\n"
                          "@etiimena\n" 
                          "2)По оформлению заказа:\n"
                          "@dnlqa")

@router.message(Command("calculate"))
@router.message(F.text.lower() == "калькулятор цены")
async def calculate(message):
    await message.answer("Можете вводить цену предмета или предметов в юанях:",
                         reply_markup = get_main_inline_keyboard()
                         )


async def send_buff_step(message: Message, index: int):
    photo, description = BUFF_STEPS[index]
    next_index = index + 1

    keyboard = None
    if next_index < len(BUFF_STEPS):
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="Следующий шаг ➡️",
                callback_data=f"buff_step:{next_index}",
            )]
        ])

    await message.answer_photo(
        photo=photo,
        caption=f"Шаг {index + 1} из {len(BUFF_STEPS)}\n\n{description}",
        reply_markup=keyboard,
    )


@router.message(Command("instruction", ignore_case=True))
@router.message(F.text.lower() == "инструкция по регистрации на buff")
async def instruction(message: Message):
    await send_buff_step(message, 0)


@router.callback_query(F.data.regexp(r"^buff_step:\d+$"))
async def next_buff_step(callback: CallbackQuery):
    await callback.answer()
    index = int(callback.data.split(":")[1])

    if isinstance(callback.message, Message) and index < len(BUFF_STEPS):
        await send_buff_step(callback.message, index)
        await callback.message.delete()