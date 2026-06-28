# AutoPrompt Executive KPI Copilot

An AI copilot that turns raw business-KPI data into **executive-ready insights**.
It adapts its summaries to each executive's reporting style ("auto-prompting"),
forecasts KPIs and flags anomalies, and delivers everything through a **FastAPI**
service and a conversational **Slack bot**.

## Architecture

```
business_kpi.csv ─► data loader ─┬─► Prophet forecast (12-month horizon)
                                 ├─► XGBoost anomaly detection
                                 └─► AutoPrompt engine ──► exec-styled summary
                                            │ (prompt_config.yml: region, KPIs, tone)
                  ┌──────────────────────────┴──────────────────────────┐
                  ▼                                                      ▼
         FastAPI /kpi_dashboard                                   Slack /ask, /modify_bot
```

## What makes it interesting

- **AutoPrompt personalisation** — instead of a fixed prompt, summaries are
  generated from an executive-preference profile (`prompt_config.yml`: focus
  region, primary KPIs, tone), so the same data is narrated differently for
  different stakeholders.
- **Forecasting + anomaly detection together** — Prophet projects each KPI
  forward; XGBoost scores points as anomalous, surfacing risks with a cause and
  an action item.
- **Two delivery surfaces** — a REST dashboard endpoint and a Slack slash-command
  interface for conversational analytics.

## Modules

| Path | Role |
|---|---|
| `analytics/data_loader.py` | Loads the KPI time series (`business_kpi.csv`) |
| `analytics/anomaly_predictor.py` | Prophet forecast + XGBoost anomaly scoring |
| `agent/autoprompt_runner.py` | Builds the executive-styled prompt from preferences |
| `api/kpi_api.py` | FastAPI `GET /kpi_dashboard` (summary + forecast + anomalies) |
| `slackbot.py` | Slack bot: `/ask` for insights, `/modify_bot` for preferences |
| `prompt_config.yml` | Executive preferences (region, KPIs, tone) |

## Run it

```bash
pip install -r requirements.txt
cp example.env .env      # add your OpenAI + Slack tokens

# API
uvicorn api.kpi_api:app --reload      # http://localhost:8000/docs
curl "http://localhost:8000/kpi_dashboard/?region=Asia-Pacific"

# Slack bot (separate shell)
python slackbot.py
```

## Tech stack

Python · **FastAPI** · **Prophet** · **XGBoost** · **Slack Bolt** · pandas ·
LangChain/OpenAI · Docker · PyYAML

## Roadmap

- Wire the AutoPrompt output into a live LLM call (currently builds the
  exec-styled prompt; the Slack handler stubs the final completion).
- Persist preferences from `/modify_bot` back into `prompt_config.yml`.
- Add a Streamlit dashboard over the same API.
