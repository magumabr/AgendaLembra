from calendar_service import get_calendar_service

print("Abrindo navegador para conectar sua conta Google...")
service = get_calendar_service()
print("✅ SUCESSO! Google Agenda conectado e token_default.json gerado!")