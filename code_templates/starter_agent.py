"""
Starter script for the Supply Chain Agent Hackathon.

Connects to an Azure AI Foundry Agent Service project, registers a simple
`query_data` tool over the shared CSV dataset, and lets you chat with it from
the command line. Use this as scaffolding — extend the tool(s) for your chosen
problem statement (see docs/problem_statements.md).

Usage:
    python starter_agent.py --smoke-test          # quick connectivity check
    python starter_agent.py                        # interactive chat loop
"""
import argparse
import json
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

TABLES = {
    "suppliers": "suppliers.csv",
    "products": "products.csv",
    "inventory": "inventory.csv",
    "orders": "orders.csv",
    "shipments": "shipments.csv",
    "demand_forecast": "demand_forecast.csv",
}


def query_data(table: str, filters: dict | None = None, limit: int = 25) -> str:
    """Tool: return rows from a named table, optionally filtered.

    filters: dict of {column: value} to exact-match filter on.
    """
    if table not in TABLES:
        return json.dumps({"error": f"Unknown table '{table}'. Valid: {list(TABLES)}"})
    df = pd.read_csv(DATA_DIR / TABLES[table])
    if filters:
        for col, val in filters.items():
            if col in df.columns:
                df = df[df[col].astype(str) == str(val)]
    return df.head(limit).to_json(orient="records")


TOOL_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "query_data",
            "description": "Query a supply chain data table (suppliers, products, "
                            "inventory, orders, shipments, demand_forecast), "
                            "optionally filtered by exact-match column values.",
            "parameters": {
                "type": "object",
                "properties": {
                    "table": {"type": "string", "enum": list(TABLES.keys())},
                    "filters": {"type": "object", "description": "column: value pairs"},
                    "limit": {"type": "integer", "default": 25},
                },
                "required": ["table"],
            },
        },
    }
]


def run_smoke_test():
    """Confirms the local data + (optionally) Foundry connection work."""
    sample = query_data("suppliers", limit=3)
    print("Local data check OK. Sample suppliers:")
    print(sample)

    endpoint = os.getenv("AI_FOUNDRY_PROJECT_ENDPOINT")
    deployment = os.getenv("AI_FOUNDRY_MODEL_DEPLOYMENT")
    if not endpoint or not deployment:
        print("\n[!] AI_FOUNDRY_PROJECT_ENDPOINT / AI_FOUNDRY_MODEL_DEPLOYMENT not set "
              "in .env — set these to test the live Foundry connection.")
        return

    try:
        from azure.ai.projects import AIProjectClient
        from azure.identity import DefaultAzureCredential

        client = AIProjectClient(endpoint=endpoint, credential=DefaultAzureCredential())
        print(f"\nConnected to Foundry project at {endpoint} (deployment: {deployment}).")
        print("Wire this client into an Agent + the query_data tool above to get started.")
    except Exception as exc:  # noqa: BLE001
        print(f"\n[!] Could not connect to Azure AI Foundry: {exc}")
        print("Check your .env values and `az login` / VS Code Azure sign-in.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args()

    if args.smoke_test:
        run_smoke_test()
    else:
        print("This starter script only implements the smoke test and the query_data "
              "tool. Build your Foundry Agent (system prompt + tool registration + "
              "chat loop) on top of this — see docs/prompting_templates.md and the "
              "Azure AI Foundry Agent Service docs linked in docs/setup_guide_azure_ai_foundry.md.")
