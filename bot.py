import telebot
from telebot import types
from datetime import datetime
import os

TOKEN = os.environ.get("8918715243:AAHn1nSFgRm8miz4Vpa_aFWNPamv34vU2zw")
BOSS_CHAT_ID = "1259173590"
bot = telebot.TeleBot(TOKEN)

user_data = {}

# --- Категории заказов ---
CATEGORIES = {
    "🎨 Дизайн": "Дизайн",
    "💻 Разработка": "Разработка",
    "📊 Консультация": "Консультация",
    "✍️ Копирайтинг": "Копирайтинг",
    "📱 SMM": "SMM",
    "🔧 Другое": "Другое"
}

# --- Клавиатура со ссылкой на профиль ---
def boss_link_markup():
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(
        text="💬 Связаться с руководством",
        url="https://t.me/sxslar"
    )
    markup.add(btn)
    return markup

# --- Главное меню ---
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("ℹ️ О компании")
    btn2 = types.KeyboardButton("👔 Руководство")
    btn3 = types.KeyboardButton("🆘 Поддержка")
    btn4 = types.KeyboardButton("📝 Оформить заказ")
    markup.add(btn1, btn2, btn3, btn4)
    return markup

# --- Меню с кнопкой "Отмена" ---
def cancel_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn = types.KeyboardButton("❌ Отменить оформление")
    markup.add(btn)
    return markup

# --- Выбор категории ---
def category_markup():
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = []
    for emoji_name, category in CATEGORIES.items():
        btn = types.InlineKeyboardButton(emoji_name, callback_data=f"cat_{category}")
        buttons.append(btn)
    markup.add(*buttons)
    return markup

# --- Подтверждение заказа ---
def confirm_markup():
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_yes = types.InlineKeyboardButton("✅ Подтверждаю", callback_data="confirm_yes")
    btn_no = types.InlineKeyboardButton("❌ Отменить", callback_data="confirm_no")
    markup.add(btn_yes, btn_no)
    return markup

# ========== КОМАНДЫ ==========

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "╔════════════════════════╗\n"
        "║  👋  *ДОБРО ПОЖАЛОВАТЬ!*  ║\n"
        "╚════════════════════════╝\n\n"
        "🖥️ *Вас приветствует виртуальный ассистент*\n"
        "мини-конторы полного цикла.\n\n"
        "📌 *Мы занимаемся:*\n"
        "• Дизайном\n"
        "• Разработкой\n"
        "• Консультациями\n"
        "• И многим другим...\n\n"
        "👇 _Выберите нужный раздел в меню ниже_"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=main_menu()
    )

@bot.message_handler(commands=['menu'])
def show_menu(message):
    text = (
        "╔════════════════════════╗\n"
        "║     📋  *ГЛАВНОЕ МЕНЮ*    ║\n"
        "╚════════════════════════╝"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown", reply_markup=main_menu())

# ========== РАЗДЕЛЫ МЕНЮ ==========

@bot.message_handler(func=lambda m: m.text == "ℹ️ О компании")
def about(message):
    text = (
        "╔════════════════════════╗\n"
        "║     ℹ️  *О КОМПАНИИ*      ║\n"
        "╚════════════════════════╝\n\n"
        "🤖 *Я — виртуальный ассистент*\n"
        "мини-конторы полного цикла.\n\n"
        "📦 *Мои обязанности:*\n"
        "• Приём и обработка заказов\n"
        "• Сортировка по категориям\n"
        "• Передача руководству\n\n"
        "👔 _Разве не видно по моему костюму?_ 😎"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=boss_link_markup()
    )

@bot.message_handler(func=lambda m: m.text == "👔 Руководство")
def my_boss(message):
    text = (
        "╔════════════════════════╗\n"
        "║    👔  *РУКОВОДСТВО*     ║\n"
        "╚════════════════════════╝\n\n"
        "👑 *Глава мини-конторы:*\n"
        "@sxslar\n\n"
        "📩 _Просьба писать только_\n"
        "_по критически важным вопросам_\n\n"
        "🙏 Спасибо за понимание!"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=boss_link_markup()
    )

@bot.message_handler(func=lambda m: m.text == "🆘 Поддержка")
def support(message):
    text = (
        "╔════════════════════════╗\n"
        "║    🆘  *ПОДДЕРЖКА*      ║\n"
        "╚════════════════════════╝\n\n"
        "👥 *Штат сотрудников:*\n"
        "12 высококлассных специалистов\n\n"
        "⚡ *Как это работает:*\n"
        "Первый освободившийся разработчик\n"
        "сразу же ответит на ваш вопрос\n\n"
        "😊 _А пока что довольствуйтесь мной!_\n\n"
        "📞 *Связь с руководством:*\n"
        "Нажмите кнопку ниже 👇"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=boss_link_markup()
    )

# ========== ОФОРМЛЕНИЕ ЗАКАЗА ==========

@bot.message_handler(func=lambda m: m.text == "📝 Оформить заказ")
def start_order(message):
    user_data[message.chat.id] = {}
    text = (
        "╔════════════════════════╗\n"
        "║  📝  *ОФОРМЛЕНИЕ ЗАКАЗА* ║\n"
        "╚════════════════════════╝\n\n"
        "👤 *Шаг 1 из 4*\n\n"
        "Введите ваше имя:"
    )
    msg = bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=cancel_menu()
    )
    bot.register_next_step_handler(msg, get_name)

def get_name(message):
    if message.text == "❌ Отменить оформление":
        cancel_order(message)
        return
    user_data[message.chat.id]['name'] = message.text
    
    text = (
        "╔════════════════════════╗\n"
        "║  📝  *ОФОРМЛЕНИЕ ЗАКАЗА* ║\n"
        "╚════════════════════════╝\n\n"
        "📂 *Шаг 2 из 4*\n\n"
        "Выберите категорию заказа:"
    )
    msg = bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=category_markup()
    )

# --- Выбор категории ---
@bot.callback_query_handler(func=lambda call: call.data.startswith("cat_"))
def category_chosen(call):
    chat_id = call.message.chat.id
    category = call.data.replace("cat_", "")
    user_data[chat_id]['category'] = category
    
    text = (
        f"✅ *Выбрана категория:* {category}\n\n"
        "╔════════════════════════╗\n"
        "║  📝  *ОФОРМЛЕНИЕ ЗАКАЗА* ║\n"
        "╚════════════════════════╝\n\n"
        "📋 *Шаг 3 из 4*\n\n"
        "Опишите ваш заказ\n"
        "подробно и чётко:"
    )
    
    bot.edit_message_text(
        text,
        chat_id,
        call.message.message_id,
        parse_mode="Markdown"
    )
    
    msg = bot.send_message(
        chat_id,
        "✍️ _Введите описание заказа..._",
        parse_mode="Markdown",
        reply_markup=cancel_menu()
    )
    bot.register_next_step_handler(msg, get_description)

def get_description(message):
    if message.text == "❌ Отменить оформление":
        cancel_order(message)
        return
    user_data[message.chat.id]['description'] = message.text
    
    text = (
        "╔════════════════════════╗\n"
        "║  📝  *ОФОРМЛЕНИЕ ЗАКАЗА* ║\n"
        "╚════════════════════════╝\n\n"
        "📞 *Шаг 4 из 4*\n\n"
        "Укажите ваш Telegram-username\n"
        "для обратной связи:"
    )
    msg = bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=cancel_menu()
    )
    bot.register_next_step_handler(msg, get_contact)

def get_contact(message):
    if message.text == "❌ Отменить оформление":
        cancel_order(message)
        return
    
    username = message.text.strip()
    if username.startswith("@"):
        username = username[1:]
    user_data[message.chat.id]['contact'] = f"@{username}"
    
    data = user_data[message.chat.id]
    text = (
        "╔════════════════════════╗\n"
        "║  📝  *ПРОВЕРКА ЗАКАЗА*  ║\n"
        "╚════════════════════════╝\n\n"
        "👤 *Имя:*\n"
        f"└─ {data['name']}\n\n"
        "📂 *Категория:*\n"
        f"└─ {data['category']}\n\n"
        "📋 *Описание:*\n"
        f"└─ {data['description']}\n\n"
        "📞 *Контакт:*\n"
        f"└─ @{username}\n\n"
        "╔════════════════════════╗\n"
        "║   ✅  *ВСЁ ВЕРНО?*     ║\n"
        "╚════════════════════════╝"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=confirm_markup()
    )

# --- Подтверждение заказа ---
@bot.callback_query_handler(func=lambda call: call.data == "confirm_yes")
def confirm_yes(call):
    chat_id = call.message.chat.id
    data = user_data.get(chat_id)
    
    if not data:
        bot.answer_callback_query(call.id, "⏳ Данные утеряны. Начните заново.")
        return
    
    # Сохраняем в файл
    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{'═'*40}\n")
        f.write(f"📅 Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
        f.write(f"🆔 ID: {chat_id}\n")
        f.write(f"👤 Имя: {data['name']}\n")
        f.write(f"📂 Категория: {data['category']}\n")
        f.write(f"📋 Заказ: {data['description']}\n")
        f.write(f"📞 Контакт: {data['contact']}\n")
        f.write(f"{'═'*40}\n")
    
    # Отправляем боссу
    try:
        boss_text = (
            "🔔 *ПОСТУПИЛ НОВЫЙ ЗАКАЗ!*\n\n"
            f"👤 *Заказчик:* {data['name']}\n"
            f"📂 *Категория:* {data['category']}\n"
            f"📋 *Описание:* {data['description']}\n"
            f"📞 *Связь:* {data['contact']}\n"
            f"🆔 *ID:* `{chat_id}`\n\n"
            "⚡ _Бот-ассистент_"
        )
        bot.send_message(BOSS_CHAT_ID, boss_text, parse_mode="Markdown")
    except:
        pass
    
    text = (
        "╔════════════════════════╗\n"
        "║   ✅  *ЗАКАЗ ПРИНЯТ!*   ║\n"
        "╚════════════════════════╝\n\n"
        f"👤 *Имя:* {data['name']}\n"
        f"📂 *Категория:* {data['category']}\n"
        f"📋 *Описание:* {data['description']}\n"
        f"📞 *Связь:* {data['contact']}\n\n"
        "⏳ _Мы свяжемся с вами_\n"
        "_в ближайшее время!_"
    )
    
    bot.edit_message_text(
        text,
        chat_id,
        call.message.message_id,
        parse_mode="Markdown"
    )
    
    bot.send_message(
        chat_id,
        "📋 *Вы в главном меню*",
        parse_mode="Markdown",
        reply_markup=main_menu()
    )
    
    del user_data[chat_id]
    bot.answer_callback_query(call.id, "✅ Заказ успешно оформлен!")

@bot.callback_query_handler(func=lambda call: call.data == "confirm_no")
def confirm_no(call):
    chat_id = call.message.chat.id
    
    text = (
        "╔════════════════════════╗\n"
        "║   ❌  *ЗАКАЗ ОТМЕНЁН*   ║\n"
        "╚════════════════════════╝\n\n"
        "_Вы можете оформить новый заказ\n"
        "в любое время_"
    )
    
    bot.edit_message_text(
        text,
        chat_id,
        call.message.message_id,
        parse_mode="Markdown"
    )
    
    bot.send_message(
        chat_id,
        "📋 *Главное меню:*",
        parse_mode="Markdown",
        reply_markup=main_menu()
    )
    
    if chat_id in user_data:
        del user_data[chat_id]
    bot.answer_callback_query(call.id, "❌ Заказ отменён")

# ========== ОТМЕНА ЗАКАЗА ==========

def cancel_order(message):
    chat_id = message.chat.id
    
    text = (
        "╔════════════════════════╗\n"
        "║   ❌  *ОФОРМЛЕНИЕ*     ║\n"
        "║   *ПРЕРВАНО*           ║\n"
        "╚════════════════════════╝\n\n"
        "_Вы всегда можете начать заново_"
    )
    
    bot.send_message(
        chat_id,
        text,
        parse_mode="Markdown",
        reply_markup=main_menu()
    )
    
    if chat_id in user_data:
        del user_data[chat_id]

# ========== ЗАГЛУШКА ==========

@bot.message_handler(func=lambda message: True)
def fallback(message):
    text = (
        "🤔 _Пожалуйста, воспользуйтесь_\n"
        "_кнопками меню для навигации_\n\n"
        "📋 Если меню пропало —\n"
        "нажмите /menu"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

print("🚀 Бот запущен и работает!")
bot.infinity_polling()