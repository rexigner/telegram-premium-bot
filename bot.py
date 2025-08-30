import os
from telegram import Update, LabeledPrice, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    PreCheckoutQueryHandler,
    MessageHandler,
    filters,
    CallbackQueryHandler,
)

# Your Telegram Bot Token
TOKEN = '8293170764:AAHdbmevWso9THCTdw1VAYJPyKYmNUH4JF4'

FREE_CHANNEL_LINK = "https://t.me/desirexnxx"
PREMIUM_LINK = "https://t.me/+nDslxDNiqadjOTMy"
MODELS_ACCESS_MESSAGE = "Thank you for your purchase! Access to talk with models will be added soon."

# Prices in smallest units (500 -> 5 Stars, 5000 -> 50 Stars)
# 5 Stars (500 units)
prices_premium = [LabeledPrice(label='Premium Access', amount=500)]
# 50 Stars (5000 units)
prices_models = [LabeledPrice(label='Talk to the Models', amount=5000)]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("Free Channel", url=FREE_CHANNEL_LINK),
            InlineKeyboardButton("Premium (5⭐)", callback_data='premium'),
        ],
        [
            InlineKeyboardButton("Talk to the models (50⭐)",
                                 callback_data='talk_models')
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Welcome! Choose an option below:",
        reply_markup=reply_markup
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    chat_id = query.message.chat_id

    if query.data == 'premium':
        await context.bot.send_invoice(
            chat_id,
            title='Premium Access',
            description='Access to the premium content',
            payload='premium',
            provider_token="",  # Empty string for Telegram Stars payments
            currency='XTR',
            prices=prices_premium,
            start_parameter='premium-access'
        )
    elif query.data == 'talk_models':
        await context.bot.send_invoice(
            chat_id,
            title='Talk to the Models',
            description='Exclusive access to chat with models',
            payload='talk_models',
            provider_token="",  # Empty string for Telegram Stars payments
            currency='XTR',
            prices=prices_models,
            start_parameter='talk-to-models'
        )


async def precheckout_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.pre_checkout_query
    if query.invoice_payload not in ['premium', 'talk_models']:
        await query.answer(ok=False, error_message="Invalid payload...")
    else:
        await query.answer(ok=True)


async def successful_payment_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    payload = update.message.successful_payment.invoice_payload
    if payload == 'premium':
        await update.message.reply_text(
            f"Thank you for your payment for Premium access!\n"
            f"Here is your invite link:\n{PREMIUM_LINK}"
        )
    elif payload == 'talk_models':
        await update.message.reply_text(MODELS_ACCESS_MESSAGE)


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(PreCheckoutQueryHandler(precheckout_callback))
    app.add_handler(MessageHandler(
        filters.SUCCESSFUL_PAYMENT, successful_payment_callback))

    app.run_polling()


if __name__ == '__main__':
    main()
