import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

APP_URL = "https://getachofikaddu-wq.github.io/getachewfikaddu/"
BOT_TOKEN = os.environ.get("BOT_TOKEN")


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        return


def run_health_server():
    port = int(os.environ.get("PORT", "10000"))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🚗 Getachew Fikadu Jirata\n\n"
        "Maaloo Afaan filadhaa.\n"
        "────────────────────\n"
        "እባክዎ ቋንቋ ይምረጡ\n"
        "────────────────────\n"
        "Please select your language."
    )

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("1 🇪🇹 Afaan Oromo", web_app=WebAppInfo(url=f"{APP_URL}?lang=om"))],
        [InlineKeyboardButton("1 🇪🇹 አማርኛ", web_app=WebAppInfo(url=f"{APP_URL}?lang=am"))],
        [InlineKeyboardButton("1 🇬🇧 English", web_app=WebAppInfo(url=f"{APP_URL}?lang=en"))],
    ])

    await update.message.reply_text(text, reply_markup=keyboard)


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing.")

    threading.Thread(target=run_health_server, daemon=True).start()

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()


if __name__ == "__main__":
    main()
