import telebot

# Token de tu bot de Telegram
TOKEN = '9259398937:AAFA9Lt1vRhcCnj0TR6MUMFhFBMnMwy00Cc'
bot = telebot.TeleBot(TOKEN)

# Comando /start y /help
@bot.message_handler(commands=['start', 'help'])
def enviar_bienvenida(message):
    bot.reply_to(message, "¡Hola! Soy tu Asistente ADSO. ¿En qué puedo ayudarte hoy?")

# Cualquier otro mensaje
@bot.message_handler(func=lambda message: True)
def responder_texto(message):
    texto_recibido = message.text
    respuesta = f"Dijiste: '{texto_recibido}'. ¡Mensaje recibido con éxito!"
    bot.reply_to(message, respuesta)

if __name__ == '__main__':
    print("Iniciando el bot...")
    print("Bot listo. Envía un mensaje en Telegram para probar.")
    bot.infinity_polling(timeout=15, long_polling_timeout=10)
