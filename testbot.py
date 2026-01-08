from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
from openai import OpenAI

# GANTI TOKEN & API KEY
TELEGRAM_TOKEN = "8512769580:AAFGPfWtxGBx4sInIxoVNEMGaTac425EM0o"
OPENAI_API_KEY = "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"

client = OpenAI(api_key=OPENAI_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Halo 👋\nSaya adalah Bot AI 🤖\nSilakan tanya apa saja!"
    )

async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Kamu adalah asisten AI yang ramah dan sopan."},
            {"role": "user", "content": user_message}
        ]
    )

    ai_text = response.choices[0].message.content
    await update.message.reply_text(ai_text)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply))

print("🤖 Bot AI berjalan...")
app.run_polling()
