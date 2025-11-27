# 🎙️ EchoFlow (Voice Workflow Agent)
The Voice Workflow Agent is an intelligent multi-agent system powered by LLMs that allows users to perform everyday productivity tasks — such as sending emails, scheduling meetings, and searching the web — using natural voice commands.

Instead of manually opening Gmail or Google Calendar, the agent listens to the user’s audio input, transcribes it, interprets the user’s intent (e.g., “schedule meeting tomorrow at 10 AM with Ravi”), and executes the appropriate action using Google APIs.

This project demonstrates a full real-world AI assistant pipeline:

🔊 Voice → Text transcription

🧠 LLM-based intent extraction

📅 Google Calendar event automation

✉️ Gmail email automation

⚙️ Multi-agent orchestration

🌐 Tool-based actions (calendar, email, search, summarization)

It is designed as a clean, modular, extensible architecture ideal for learning or building production-ready AI agents.
## 🎯 Features
✓ Voice-Based Intent Parsing

Speak a command like:

“Schedule a meeting tomorrow at 10 AM with Ravi.”

The LLM extracts date, time, attendees, and summary.

✓ Google Calendar Integration

Create events

Edit events

View events

Delete events

✓ Google Gmail Tool

Send emails using natural language:

“Send an email to Riya saying I will be late today.”

✓ Web Search + Summarizer Tools

The agent can search the internet and summarize results.

✓ Fully Modular Agent Orchestration

All tools are coordinated by an Orchestrator Agent.

## 🧩 Project Structure

```
voice-workflow-agent/
│
├── agent_core/
│   ├── orchestrator_agent.py
│   ├── intent_parser.py
│   ├── tools/
│   │   ├── calendar_tool.py
│   │   ├── gmail_tool.py
│   │   ├── search_tool.py
│   │   ├── summary_tool.py
│   │   └── __init__.py
│   ├── __init__.py
│
├── config.py
├── main.py
├── .gitignore
├── README.md
└── requirements.txt
```
## 🧠 Architecture Diagram


```
      🎤 Voice Input
             |
             v
     [ Speech-to-Text ]
             |
             v
     "Schedule meeting tomorrow at 10AM"
             |
             v
      [ Intent Parser ]
             |
             |  Extracts:
             |  - action: create_event
             |  - summary: "Meeting with Ravi"
             |  - date & time
             |  - attendees
             v
   ---------------------------
   |  Orchestrator Agent    |
   ---------------------------
       |       |       |
       |       |       |
       v       v       v
 [Calendar] [Gmail] [Search/Summary]
      Tools      Tools         Tools
       |          |            |
       v          v            v
 Google Calendar   Gmail     Web Results
       API         API
```
## ⚙️ Installation Instructions
1️⃣ Clone the Repository
```
git clone https://github.com/<your-username>/voice-workflow-agent.git
cd voice-workflow-agent
```
2️⃣ Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate
```
3️⃣ Install Requirements
```
pip install -r requirements.txt
```
4️⃣ Add Your ```.env``` File
```
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
OPENAI_API_KEY=your_api_key
```
What each variable means:

GOOGLE_CLIENT_SECRET → The OAuth2 credentials downloaded from Google Cloud.

GOOGLE_TOKEN_FILE → The file where the project stores your refreshed OAuth token after first login.

OPENAI_API_KEY → Your OpenAI or Gemini API key (depending on which model you use).

5️⃣ Enable Required Google APIs

Go to:
👉 https://console.cloud.google.com/apis/library

Enable:

✔ Google Calendar API

✔ Gmail API

6️⃣ Download OAuth Credentials (VERY IMPORTANT)

Go to:
👉 Google Cloud Console → Credentials → Create Credentials → OAuth Client ID

If it asks to configure a Consent Screen, select:

User Type → External

App Name → Anything (e.g., Voice Agent)

Developer Email → your email

Then:

Create OAuth Client ID:

Application Type → Desktop App

Download the JSON → rename it to credentials.json

Place it in the root folder of your project.
```
voice-workflow-agent/
    credentials.json  ← must be here
```
7️⃣ First-Time Authentication (Generates token.json)
```
python main.py
```
On first run:

It opens a browser window.

You log in with your Google account.

Google returns a token → saved as token.json automatically.

This file is what allows your agent to send emails & create events without re-authenticating every time.

## 📌 What Are credentials.json and token.json?
| File                 | Purpose                                                                 |
| -------------------- | ----------------------------------------------------------------------- |
| **credentials.json** | OAuth client secrets downloaded from Google Cloud                       |
| **token.json**       | Automatically generated file storing your OAuth access + refresh tokens |


<img width="1163" height="647" alt="image" src="https://github.com/user-attachments/assets/8710b6c0-9ce0-47a8-9bb6-e25042adf09c" />

## 🚀 Future Improvements
🔹 1. Better Natural-Language Understanding

Fix incorrect date/time parsing (your current improvement task).

🔹 2. Add Voice Output (Text-to-Speech)

Speak back the confirmation.

🔹 3. Add More Smart Tools

WhatsApp automation

Weather queries

Reminders

Note-taking

🔹 4. Webhook Mode

Convert this into a real-time voice assistant API.

## 🙌 Contribution

Pull requests and feature suggestions are welcome!

