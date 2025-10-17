# AutoPrompt Executive KPI Copilot

## Features
- Learns and adapts to executive reporting style for KPI summaries (Asia-Pacific, etc)
- Slack command interface for conversational analytics (LLM-powered)
- Real business anomaly detection (XGBoost + Prophet) for KPIs
- FastAPI endpoints for dashboard, summary, and AI insights
- Containerized (Docker) for seamless cloud or local deployment

## Quickstart
1. Update `.env` with your OpenAI and Slack tokens
2. `pip install -r requirements.txt`
3. Start API: `uvicorn api.kpi_api:app --reload`
4. In another shell: Start Slackbot or run Jupyter notebook
---

**Inspired by 2025 global job demands for data analysts combining AI, prompt-learners, analytics, and cloud APIs.**

