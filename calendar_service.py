import os
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar.events']

def get_calendar_service(user_id: str = "default"):
    """Autentica via OAuth 2.0 e retorna o serviço do Google Calendar."""
    token_file = f"token_{user_id}.json"  # Em produção, salvar criptografado no PostgreSQL
    creds = None

    if os.path.exists(token_file):
        creds = Credentials.from_authorized_user_file(token_file, SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_file, 'w') as token:
            token.write(creds.to_json())

    return build('calendar', 'v3', credentials=creds)

# --- TOOLS QUE O GEMINI VAI CHAMAR ---

def consultar_disponibilidade(data_inicio_iso: str, data_fim_iso: str) -> dict:
    """
    Consulta eventos no Google Agenda dentro de um intervalo de tempo.
    Use formato ISO 8601 com fuso de Brasília, ex: '2026-11-26T08:00:00-03:00'.
    """
    service = get_calendar_service()
    events_result = service.events().list(
        calendarId='primary',
        timeMin=data_inicio_iso,
        timeMax=data_fim_iso,
        singleEvents=True,
        orderBy='startTime'
    ).execute()
    events = events_result.get('items', [])

    if not events:
        return {"status": "livre", "eventos": []}

    lista = [
        {
            "id": e["id"],
            "titulo": e.get("summary", "Sem título"),
            "inicio": e["start"].get("dateTime", e["start"].get("date")),
            "fim": e["end"].get("dateTime", e["end"].get("date"))
        }
        for e in events
    ]
    return {"status": "ocupado", "eventos": lista}


def criar_evento(
    titulo: str,
    data_inicio_iso: str,
    duracao_minutos: int = 60,
    descricao: str = "",
    alerta_minutos_antes: int = 30
) -> dict:
    """
    Cria um novo evento no Google Agenda com alerta nativo configurado.
    data_inicio_iso deve estar no formato ISO 8601 com fuso -03:00 (ex: '2026-11-26T15:00:00-03:00').
    """
    service = get_calendar_service()
    dt_inicio = datetime.fromisoformat(data_inicio_iso)
    dt_fim = dt_inicio + timedelta(minutes=duracao_minutos)

    evento = {
        'summary': titulo,
        'description': descricao,
        'start': {'dateTime': dt_inicio.isoformat(), 'timeZone': 'America/Sao_Paulo'},
        'end': {'dateTime': dt_fim.isoformat(), 'timeZone': 'America/Sao_Paulo'},
        'reminders': {
            'useDefault': False,
            'overrides': [
                {'method': 'popup', 'minutes': alerta_minutos_antes},
            ],
        },
    }

    criado = service.events().insert(calendarId='primary', body=evento).execute()
    return {
        "status": "sucesso",
        "link": criado.get("htmlLink"),
        "titulo": titulo,
        "inicio": data_inicio_iso,
        "alerta_minutos": alerta_minutos_antes
    }