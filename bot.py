from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

# توکن از متغیر محیطی گرفته میشه
TOKEN = os.environ.get("8578374039:AAGi4dkn0yrdpm94bldyx7_XN4wYNoQX9Yc")

books = {
    "python": "📘 کتاب آموزش پایتون\nلینک: https://example.com/python.pdf",
    "ai": "🤖 کتاب هوش مصنوعی\nلینک: https://example.com/ai.pdf",
    "linux": "🐧 کتاب لینوکس\nلینک: https://example.com/linux.pdf"
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 به کتابخانه خوش آمدید!\n"
        "دستورات:\n/books → لیست کتاب‌ها\n/search اسم → جستجو کتاب"
    )

async def books_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "📖 کتاب‌های موجود:\n"
    for book in books:
        text += f"• {book}\n"
    await update.message.reply_text(text)

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("❗ اسم کتاب رو بنویس\nمثال: /search python")
        return
    key = context.args[0].lower()
    if key in books:
        await update.message.reply_text(books[key])
    else:
        await update.message.reply_text("❌ کتاب پیدا نشد")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("books", books_list))
app.add_handler(CommandHandler("search", search))

app.run_polling()
