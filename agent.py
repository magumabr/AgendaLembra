import os
import time
from datetime import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types
from calendar_service import consultar_disponibilidade, criar_evento

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options={'api_version': 'v1beta'}
)

# Dicionário simples em memória para manter o histórico por usuário do Telegram
# (Na fase final, persistir no PostgreSQL)
sessoes_chat = {}

def obter_chat_agente(user_id: int):
    if user_id not in sessoes_chat:
        agora = datetime.now().strftime("%Y-%m-%d %H:%M (%A)")
        system_prompt = f"""
        Você é o AgendaLembra, um assistente pessoal inteligente de agenda.
        Data e hora atual (Brasília): {agora}. Fuso horário padrão: -03:00.

        REGRAS IMPORTANTES:
        1. NUNCA invente data, horário ou título. Se o usuário pedir para marcar algo sem informar 
           a data ou a hora, pergunte educadamente o que está faltando antes de chamar 'criar_evento'.
        2. ANTES de chamar 'criar_evento', SEMPRE chame 'consultar_disponibilidade' no mesmo horário 
           para verificar se há conflito. Se houver conflito, avise o usuário e pergunte se deseja 
           marcar mesmo assim ou escolher outro horário.
        3. Se o usuário não especificar o alerta, use 30 minutos antes por padrão e informe isso na confirmação.
        4. Seja conciso, amigável e responda sempre em português do Brasil.
        """

        config = types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[consultar_disponibilidade, criar_evento],
            temperature=0.2,
        )
        sessoes_chat[user_id] = client.chats.create(
            model="gemini-3.5-flash-lite",
            config=config
        )
    return sessoes_chat[user_id]

def processar_mensagem_texto(user_id: int, texto: str) -> str:
    chat = obter_chat_agente(user_id)
    for tentativa in range(3):
        try:
            response = chat.send_message(texto)
            return response.text
        except Exception as e:
            if "503" in str(e) and tentativa < 2:
                time.sleep(2)  # Espera 2 segundos e tenta de novo
                continue
            raise e

def processar_mensagem_audio(user_id: int, caminho_audio: str) -> str:
    chat = obter_chat_agente(user_id)
    with open(caminho_audio, "rb") as f:
        audio_bytes = f.read()
    
    response = chat.send_message([
        types.Part.from_bytes(data=audio_bytes, mime_type="audio/ogg"),
        "Ouça o áudio do usuário e atenda ao pedido dele seguindo suas instruções."
    ])
    return response.text