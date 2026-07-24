from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8867704818:AAGCOuMUv_OPNwtCBFsrNsTlecYG1HMh1mg"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🚨 PRÉVIAS DO VIP", url="https://t.me/+jHgBpjDoyow3NGRh")],
        [InlineKeyboardButton("⭐️ COMBO VIPS", url="https://t.me/Combotbt_bot")],
        [InlineKeyboardButton("🔴 PROIBIDINHOS", url="https://t.me/Sonhodomel_bot")],
        [InlineKeyboardButton("✅ VIP DOS CRIAS", url="https://t.me/malvadosvip_bot")],
        [InlineKeyboardButton("🍼 VIP DOS MUCILON", url="https://t.me/Sonhodomel_bot")],
        [InlineKeyboardButton("😈 HÉTEROS ENGANADOS", url="https://t.me/tvglobinho_bot")],
        [InlineKeyboardButton("🍌 VIP BANANAS FAMOSAS", url="https://t.me/Acesso_agorabot")],
        [InlineKeyboardButton("🏚️ MALOKAS & MENDIGO", url="https://t.me/malokasxp_bot")],
        [InlineKeyboardButton("🎬 VIP LIVES E CHAMADAS", url="https://t.me/safadinhosbr_bot")]
    ]

    await update.message.reply_text(
        "👋 Bem-vindo à NG!\n\nEscolha um dos nossos bots abaixo:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
