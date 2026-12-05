from santa_memory import Santa_memory
import telebot
from telebot import types

sm = Santa_memory()

bot = telebot.TeleBot("9114555407:AAGf1Uo-pb0JOJQaFUqfuDfPKLTPJ1-kIdE")

def fix_name(name):
    arr = name.split(" ")
    return "*".join(arr)

def defix_name(name):
    arr = name.split("*")
    return " ".join(arr)


start_keyboard = types.InlineKeyboardMarkup()
sk1 = types.InlineKeyboardButton("Доєднатись до спільноти", callback_data="join")
sk2 = types.InlineKeyboardButton("Створити спільноту", callback_data="create")
sk3 = types.InlineKeyboardButton("Керувати спільнотою", callback_data="edit")
sk4 = types.InlineKeyboardButton("Приєднані спільноти", callback_data="member")
start_keyboard.row(sk1)
start_keyboard.row(sk2)
start_keyboard.row(sk3)
start_keyboard.row(sk4)

def on_create(message):
    name = message.text
    msg = bot.send_message(message.from_user.id, "Вкажіть ім'я, яке буде відображатись користувачам спільноти")
    bot.register_next_step_handler(msg, on_create_owner_name, name)

def on_create_owner_name(message, name):
    username = message.text
    sm.create_project(name, {"id": message.from_user.id, "name": username})
    bot.send_message(message.from_user.id, "Спільноту створено")

def on_join(message, p_name):
    username = message.text
    posible = sm.get_posible_projects(message.from_user.id)
    if not p_name in posible:
        bot.send_message(message.from_user.id, "Ви вже додались до цієї спільноти")
        return
    sm.add_member(p_name, message.from_user.id, username)
    bot.send_message(message.from_user.id, f"Ви успішно додались до спільноти {p_name}")
    


@bot.message_handler(commands=["start"])
def on_start(message):
    bot.send_message(message.from_user.id, 'Вітаю в Таємний Санта', reply_markup=start_keyboard)


@bot.callback_query_handler(func=lambda call: True)
def on_call(call):
    if call.data == "create":
        msg = bot.send_message(call.from_user.id, "Введіть назву нової спільноти")
        bot.register_next_step_handler(msg, on_create)
    elif call.data == "join":
        projects = sm.get_posible_projects(call.from_user.id)
        keyboard = types.InlineKeyboardMarkup()
        for p in projects:
            button = types.InlineKeyboardButton(p, callback_data=f"joinP_{p}")
            keyboard.row(button)
        bot.send_message(call.from_user.id, "Оберіть спільноту", reply_markup=keyboard)
    elif "joinP" in call.data:
        p_name = call.data.split("_")[1]
        msg = bot.send_message(call.from_user.id, "Вкажіть ім'я, яке буде відображатись користувачам спільноти")
        bot.register_next_step_handler(msg, on_join, p_name)
    elif call.data == "edit":
        p = sm.get_owners_projects(call.from_user.id)
        keyboard = types.InlineKeyboardMarkup()
        for name in p:
            button = types.InlineKeyboardButton(name, callback_data=f"editP_{name}")
            keyboard.row(button)
        bot.send_message(call.from_user.id, "Оберіть спільнотиу для керування",reply_markup=keyboard)
    elif "editP" in call.data:
        p_name = call.data.split("_")[1]
        keyboard = types.InlineKeyboardMarkup()
        b1 = types.InlineKeyboardButton(f"Активувати {p_name}", callback_data=f"activateP_{p_name}")
        b2 = types.InlineKeyboardButton(f"Видалити {p_name}", callback_data=f"deleteP_{p_name}")
        keyboard.row(b1)
        keyboard.row(b2)
        bot.send_message(call.from_user.id, f"Керування {p_name}", reply_markup=keyboard)
    elif "deleteP" in call.data:
        p_name = call.data.split("_")[1]
        sm.delete_project(p_name)
        bot.send_message(call.from_user.id,f"Спільноту {p_name} видалено")
    elif "member" == call.data:
        projects = sm.get_projects_by_user_id(call.from_user.id)
        keyboard = types.InlineKeyboardMarkup()
        for p in projects:
            button = types.InlineKeyboardButton(p, callback_data=f"memberP_{fix_name(p)}")
            keyboard.row(button)
        bot.send_message(call.from_user.id, "Приєднані спільноти", reply_markup=keyboard)
    elif "memberP_" in call.data:
        p_name = defix_name(call.data.split("_")[1])
        keyboard = types.InlineKeyboardMarkup()
        b1 = types.InlineKeyboardButton("Подарунок для?", callback_data=f"giftP_{fix_name(p_name)}")
        b2 = types.InlineKeyboardButton("Залишити спільноту", callback_data=f"leaveP_{fix_name(p_name)}")
        keyboard.row(b1)
        keyboard.row(b2)
        bot.send_message(call.from_user.id, f"Спільнота {p_name}", reply_markup=keyboard)
    elif "leaveP_" in call.data:
        p_name = defix_name(call.data.split("_")[1])
        sm.delete_member(call.from_user.id, p_name)
        bot.send_message(call.from_user.id, f"Ви залишили спільноту {p_name}")


bot.polling()