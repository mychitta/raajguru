
from fastapi import APIRouter, Request
import openai
import os
from telegram import Update
from telegram.ext import Application, ContextTypes, CommandHandler, MessageHandler, filters

router = APIRouter()

openai.api_key = os.getenv("OPENAI_API_KEY")
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

application = Application.builder().token(BOT_TOKEN).build()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌟 Welcome to the Divine Gita Bot 🌟\n"
        "Ask your question about life, decisions, or spirituality.\n"
        "Type /help to know more."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🙏 Ask anything. The answer will be based on the wisdom of the Shreemad Bhagavad Gita."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an enlightened guide who always answers with reference to Bhagavad Gita. "
                    "Start your answer with the chapter and verse (e.g., BG 2.47) and then explain in simple terms."
                ),
            },
            {"role": "user", "content": user_input},
        ],
    )
    await update.message.reply_text(response.choices[0].message["content"])

application.add_handler(CommandHandler("start", start))
application.add_handler(CommandHandler("help", help_command))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

@router.post("/api/telegram")
async def telegram_webhook(req: Request):
    data = await req.json()
    await application.update_queue.put(Update.de_json(data, application.bot))
    return {"status": "ok"}
