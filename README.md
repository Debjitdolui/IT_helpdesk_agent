# IT Helpdesk Agent (V1 - Local Gemini Mode)

Modular LangGraph IT Helpdesk Agent backed by simulated Python dictionary data.
Currently configured to use **Google Gemini** (`langchain-google-genai`) for local testing before switching to **Amazon Bedrock** and deploying on **AWS Bedrock AgentCore**.

## Project Structure

```plaintext
it_helpdesk_agent/
├── data.py          # Mock database (SOLUTIONS, TICKETS, SERVICES)
├── tools.py         # Four LangChain @tool functions
├── state.py         # AgentState (TypedDict + add_messages)
├── prompts.py       # System prompt
├── llm.py           # Gemini LLM config (swap to Bedrock later)
├── graph.py         # Compiled LangGraph workflow (`workflow`)
├── main.py          # Interactive CLI with message tracing
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup (run manually)

```powershell
cd E:\AI_ChatBot\it_helpdesk_agent
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Add your real Gemini API key to `.env` (`GOOGLE_API_KEY=...`), then run:

```powershell
python main.py
```

## Sample Test Prompts

- `Hello` (no tool call)
- `My VPN is not working` (`search_solution`)
- `Is Outlook down?` (`check_service_status`)
- `Create a ticket for my laptop` (`create_ticket`)
- `What is the status of INC1001?` (`get_ticket_status`)
- `Check ticket INC9999` (missing ticket handling)
- `Check my ticket status` (asks for ticket ID)
- `If Outlook is down, create a ticket` (multi-tool execution)

## Next Steps

1. Verify local behavior with Gemini.
2. Swap `llm.py` to `ChatBedrockConverse` (`langchain-aws` + `boto3`).
3. Add `agent.py` and deploy to AWS Bedrock AgentCore Runtime.
