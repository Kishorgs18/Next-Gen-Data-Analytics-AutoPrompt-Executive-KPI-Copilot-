"""FastAPI service: KPI dashboard with AutoPrompt summary, forecast, anomalies."""
from fastapi import FastAPI, Query

from analytics.data_loader import load_kpi_data
from analytics.anomaly_predictor import prophet_forecast, xgboost_anomaly
from agent.autoprompt_runner import create_prompt
from agent.llm import get_completion

app = FastAPI(title="AutoPrompt Executive KPI Copilot")


@app.get("/kpi_dashboard/")
def get_dashboard(region: str = Query(...)):
    df = load_kpi_data()
    summary = f"Recent data for {region}: Revenue and Churn KPIs analyzed."
    kpis = ["Revenue", "Churn"]

    prompt = create_prompt(summary, kpis, region)
    auto_summary = get_completion(prompt)          # real LLM call (graceful if no key)

    forecast = prophet_forecast(df).tail(5).to_dict(orient="records")
    anomaly_scores = xgboost_anomaly(df).tail(5).to_dict(orient="records")
    return {
        "auto_summary": auto_summary,
        "prompt": prompt,
        "forecasts": forecast,
        "anomalies": anomaly_scores,
    }
