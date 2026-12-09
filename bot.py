import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from agent import processar_mensagem_texto, processar_mensagem_audio

load_dotenv()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Olá! Sou o AgendaLembra 🤖📅\n"
        "Pode me mandar um texto ou áudio dizendo o que quer agendar ou consultar na sua agenda!"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    conectado = os.path.exists("token_default.json")
    estado_google = "🟢 Conectado ao Google Agenda" if conectado else "🔴 Desconectado (rode conectar_google.py)"
    await update.message.reply_text(
        f"📊 *Status do AgendaLembra*\n\n"
        f"🤖 Agente IA: 🟢 Online (Gemini API)\n"
        f"📅 Calendário: {estado_google}\n"
        f"🎙️ Suporte a Áudio: 🟢 Ativo",
        parse_mode="Markdown"
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    texto = update.message.text
    await update.message.chat.send_action("typing")
    
    try:
        resposta = processar_mensagem_texto(user_id, texto)
        await update.message.reply_text(resposta)
    except Exception as e:
        await update.message.reply_text(f"Ops, tive um problema ao processar: {e}")

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    await update.message.chat.send_action("typing")
    
    voice_file = await update.message.voice.get_file()
    caminho_temp = f"audio_{user_id}.ogg"
    await voice_file.download_to_drive(caminho_temp)
    
    try:
        resposta = processar_mensagem_audio(user_id, caminho_temp)
        await update.message.reply_text(resposta)
    except Exception as e:
        await update.message.reply_text(f"Erro ao processar áudio: {e}")
    finally:
        if os.path.exists(caminho_temp):
            os.remove(caminho_temp)

if __name__ == '__main__':
    app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))
    
    print("Bot AgendaLembra rodando...")
    app.run_polling()