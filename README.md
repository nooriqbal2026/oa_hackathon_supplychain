# Supply Chain Agent Hackathon

Turning data foundations into AI-driven solutions embedded in day-to-day operations.

A one-day, in-person hackathon for Capgemini Invent data analysts to build a first
agentic solution — a **supply chain agent** — using Azure AI Foundry and VS Code, on
a shared synthetic dataset.

## What's in this repo

```
supply-chain-agent-hackathon/
├── README.md
├── team_task_list.md
├── data/                        # shared synthetic supply chain dataset
│   ├── suppliers.csv
│   ├── products.csv
│   ├── inventory.csv
│   ├── orders.csv
│   ├── shipments.csv
│   ├── demand_forecast.csv
│   └── data_dictionary.md
├── docs/
│   ├── problem_statements.md          # pick one per team
│   ├── setup_guide_azure_ai_foundry.md
│   ├── prompting_templates.md
│   ├── responsible_ai_checklist.md
│   └── judging_criteria.md
├── templates/
│   ├── agent_prompt_template.md
│   └── presentation_template_outline.md
└── code_templates/
    ├── requirements.txt
    └── starter_agent.py
```

## Quick start
1. Read `docs/setup_guide_azure_ai_foundry.md` and complete setup **before** the day.
2. On the day, form a group of 3–5 and pick a problem from `docs/problem_statements.md`.
3. Build your agent in VS Code against Azure AI Foundry, using `data/` as your source
   and `code_templates/starter_agent.py` as scaffolding.
4. Fill in `templates/agent_prompt_template.md` as you go.
5. Present using `templates/presentation_template_outline.md` — live demo required.
6. Complete `docs/responsible_ai_checklist.md` before your demo.

## Dataset
All data in `/data` is synthetic and safe to use — no real client or personal data.
See `data/data_dictionary.md` for full schema and suggested joins.

## Tech stack
- **Azure AI Foundry** (Foundry Workspace + Agent Service) for building and hosting
  the agent
- **VS Code** with the Azure AI Foundry extension for local development
- **Python** (pandas, azure-ai-projects, azure-identity) for the data tool layer

## Support during the hackathon
Facilitators, SMEs and a tool expert are on hand throughout — flag blockers early
rather than losing time to setup issues.
