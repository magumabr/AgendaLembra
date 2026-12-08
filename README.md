# 🤖📅 AgendaLembra

**Agente Inteligente de Gestão de Compromissos Integrado ao Telegram e Google Agenda**

O **AgendaLembra** é um assistente conversacional baseado em Inteligência Artificial desenvolvido como projeto integrador da disciplina de **Inteligência Artificial** (6º semestre de Engenharia da Computação – UniCEUB, 2026.2). Ele permite que usuários gerenciem seus compromissos no Google Agenda por meio de mensagens de texto ou áudio diretamente no Telegram, reduzindo esquecimentos e conflitos de horário.

---

## 🎯 Funcionalidades Principais

* **Interação Multimodal (Texto e Áudio):** Compreensão nativa de mensagens de texto e notas de voz (`.ogg`) enviadas no Telegram utilizando a **Gemini API**.
* **Function Calling (Chamada de Ferramentas):** Tradução automática de pedidos em linguagem natural para operações reais na **Google Calendar API** (criar, consultar, editar e excluir eventos).
* **Preenchimento Interativo de Lacunas (*Slot Filling*):** Caso o usuário omita informações essenciais (como data ou horário), o agente solicita os dados faltantes antes de confirmar o agendamento.
* **Verificação Proativa de Conflitos:** Antes de criar um novo evento, o agente consulta a agenda para alertar sobre possíveis sobreposições de horário.
* **Alertas Nativos no Google Agenda:** Configuração automática de lembretes nativos (padrão de 30 minutos antes ou personalizável pelo usuário).
* **Autenticação Segura (OAuth 2.0):** Integração direta com a conta Google do usuário sem exposição de senhas no chat.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.11+
* **Inteligência Artificial:** Google Gemini API (`google-genai`) com suporte a *Function Calling* e áudio multimodal.
* **Interface Conversacional:** Telegram Bot API (`python-telegram-bot` / FastAPI para Webhook).
* **Gestão de Eventos:** Google Calendar API (`google-api-python-client`, `google-auth-oauthlib`).
* **Segurança e Variáveis de Ambiente:** `python-dotenv`, OAuth 2.0 e diretrizes de conformidade com a LGPD.

---

## 📂 Estrutura do Repositório

```text
AgendaLembra/
├── agent.py                                  # Configuração do agente Gemini, System Prompt e Function Calling
├── bot.py                                    # Bot do Telegram (handlers de /start, texto e áudio)
├── calendar_service.py                       # Integração OAuth 2.0 e funções da Google Calendar API
├── requirements.txt                          # Dependências Python do projeto
├── .env.example                              # Modelo de variáveis de ambiente
├── .gitignore                                # Proteção contra versionamento de chaves e credenciais
└── AgendaLembra_Documento_de_Visao_v1.1.docx # Documento de Visão completo (normas ABNT)
```

---

## 🚀 Como Executar o Projeto Localmente

### 1. Pré-requisitos
Antes de iniciar, gere as seguintes credenciais:
1. **Telegram Bot Token:** Crie um bot via `@BotFather` no Telegram.
2. **Gemini API Key:** Gere uma chave gratuita no [Google AI Studio](https://aistudio.google.com/).
3. **Google Calendar API (`credentials.json`):** Ative a *Google Calendar API* no [Google Cloud Console](https://console.cloud.google.com/), configure a tela de permissão OAuth (adicionando seu e-mail em *Usuários de teste*) e baixe o arquivo JSON de credenciais (tipo *Aplicativo para computador*) como `credentials.json` na raiz do projeto.

### 2. Instalação
Clone o repositório e instale as dependências:

```bash
git clone https://github.com/magumabr/AgendaLembra.git
cd AgendaLembra
pip install -r requirements.txt
```

### 3. Configuração das Variáveis de Ambiente
Crie um arquivo `.env` na raiz do projeto baseado no `.env.example`:

```env
TELEGRAM_TOKEN=seu_token_do_botfather_aqui
GEMINI_API_KEY=sua_chave_do_google_ai_studio_aqui
```

### 4. Execução
Inicie o bot com o comando:

```bash
python bot.py
```

Abra o seu bot no Telegram, envie `/start` e teste enviando mensagens como *"Marca dentista amanhã às 15h"* ou um áudio perguntando sua disponibilidade. Na primeira interação com a agenda, uma janela do navegador será aberta para autorizar o acesso via Google OAuth 2.0.

---

## 📄 Documentação

O Documento de Visão detalhado — contendo escopo, arquitetura cognitiva, fluxo OAuth 2.0, análise de *Rate Limits*, segurança e adequação à LGPD — está disponível neste repositório no arquivo [`AgendaLembra_Documento_de_Visao_v1.1.docx`](./AgendaLembra_Documento_de_Visao_v1.1.docx).

---

## 👥 Equipe de Desenvolvimento

Projeto desenvolvido no **Centro Universitário de Brasília (UniCEUB)** – Engenharia da Computação (6º Semestre – 2026.2).

* **Professor Coordenador:** Prof. Nikson Bernardes Fernandes Ferreira
* **Gestor do Projeto:** Luã Botelho
* **Equipe de Desenvolvimento:**
  * Állia Massouh
  * Luã Botelho
  * Maurício Mancuso