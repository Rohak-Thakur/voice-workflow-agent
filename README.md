# 🎙️ Voice Workflow Agent
An AI-powered voice assistant that can schedule calendar events, send emails, search the web, and summarize content using LLM tools.
## ⭐ Overview

Voice Workflow Agent is a modular voice-driven automation system built using:

Python

Google Calendar API

Google Gmail API

Large Language Models (LLMs)

Custom Tools (Calendar Tool, Email Tool, Search Tool, Summary Tool)

The agent converts voice → text → intent → action and performs tasks such as scheduling meetings or sending emails automatically.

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
5️⃣ Run the App
```
python main.py
```
