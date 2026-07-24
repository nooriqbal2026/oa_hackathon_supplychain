# Team Task Lists

Pick **one** problem statement at Team Formation (11:00–11:15) and follow that
section's checklist for the rest of the day. All teams share the same dataset in
`/data` — see `docs/problem_statements.md` for the full problem descriptions and
`docs/prompting_templates.md` / `templates/agent_prompt_template.md` for supporting
templates.

Tick items off as you go — it doubles as your evidence trail for judging.

---

## Team 1 — Supplier Risk Copilot

**Goal:** rank suppliers most likely to miss upcoming orders, with a plain-English reason for each.

### Team Formation (11:00–11:15)
- [ ] Confirm all 3–4 members and assign an SME mentor
- [ ] Agree who owns: data/tools, prompting, testing, demo narrative
- [ ] Skim `suppliers.csv` and `orders.csv` in `data/data_dictionary.md`

### Hack Session 1 (11:15–12:30)
- [ ] Set up Foundry workspace and connect from VS Code
- [ ] Clone `code_templates/starter_agent.py`, run the smoke test
- [ ] Build a `query_data` call that pulls supplier on-time %, defect rate, risk tier
- [ ] Draft a system prompt (see `docs/prompting_templates.md`) instructing the agent to ground every answer in real rows
- [ ] Get one working end-to-end answer to: *"Which suppliers are riskiest for our Electronics orders?"*

### Lunch & Networking (12:30–13:15)
- [ ] Ask your SME: does the risk logic make business sense, or is something missing (e.g. contract value, region)?

### Hack Session 2 (13:15–15:00)
- [ ] Add a `calculate_risk_score` tool combining on-time %, defect rate, and risk tier
- [ ] Test an edge case: ask about a supplier with no recent orders — does it say so, or guess?
- [ ] **Stretch:** have the agent draft a mitigation email to a flagged supplier
- [ ] Complete `docs/responsible_ai_checklist.md`
- [ ] Log 3+ example Q&A pairs in `templates/agent_prompt_template.md`

### Midpoint Check-in (15:00–15:30)
- [ ] Report progress; flag any blockers to facilitators
- [ ] Confirm you can demo live, not just show a screenshot

### Demo Prep (15:30–16:30)
- [ ] Fill out `templates/presentation_template_outline.md`
- [ ] Pick your 2–3 live demo questions and rehearse them
- [ ] Prepare one responsible-AI example (a question it correctly refused to guess on)

### Judging Panel (16:30–17:30)
- [ ] Present live: problem → approach → demo → responsible AI → next steps
- [ ] Be ready for Q&A on why a specific supplier was ranked where it was

---

## Team 2 — Stockout Early-Warning Agent

**Goal:** flag products likely to stock out in the next 4 weeks and recommend a reorder quantity.

### Team Formation (11:00–11:15)
- [ ] Confirm members and SME mentor
- [ ] Assign roles: data/tools, prompting, testing, demo narrative
- [ ] Review `inventory.csv`, `demand_forecast.csv`, `products.csv` in the data dictionary

### Hack Session 1 (11:15–12:30)
- [ ] Set up Foundry workspace, connect from VS Code, run the smoke test
- [ ] Build a tool that joins `inventory.on_hand_qty` + `in_transit_qty` against `demand_forecast.forecast_units`
- [ ] Write a system prompt that grounds answers in these joined figures
- [ ] Get a working answer to: *"Will product PRD-0032 stock out in the next month at warehouse WH-LON?"*

### Lunch & Networking (12:30–13:15)
- [ ] Check with your SME: is a simple demand-vs-stock comparison enough, or should lead time factor in?

### Hack Session 2 (13:15–15:00)
- [ ] Add reorder quantity logic using `products.reorder_point` / `reorder_qty`
- [ ] Test an edge case: a product with no forecast data — does the agent flag the gap?
- [ ] **Stretch:** have the agent draft a purchase order summary ready for approval
- [ ] Complete `docs/responsible_ai_checklist.md`
- [ ] Log example Q&A pairs in `templates/agent_prompt_template.md`

### Midpoint Check-in (15:00–15:30)
- [ ] Report progress and refocus if you've scope-crept

### Demo Prep (15:30–16:30)
- [ ] Fill out `templates/presentation_template_outline.md`
- [ ] Rehearse 2–3 live questions across different products/warehouses

### Judging Panel (16:30–17:30)
- [ ] Present live and demo the reorder recommendation end to end

---

## Team 3 — Shipment Delay Investigator

**Goal:** given an order ID, explain the likely cause of a delay and estimate a revised delivery date.

### Team Formation (11:00–11:15)
- [ ] Confirm members and SME mentor
- [ ] Assign roles: data/tools, prompting, testing, demo narrative
- [ ] Review `orders.csv` and `shipments.csv`, note the `order_id` join

### Hack Session 1 (11:15–12:30)
- [ ] Set up Foundry workspace, connect from VS Code, run the smoke test
- [ ] Build a tool that traces an `order_id` through `shipments.csv`
- [ ] Write a system prompt covering carrier/mode context and historical performance
- [ ] Get a working answer to: *"Why was order PO-00184 delayed, and when will it now arrive?"*

### Lunch & Networking (12:30–13:15)
- [ ] Ask your SME which factors (mode, carrier, region) most credibly explain delays

### Hack Session 2 (13:15–15:00)
- [ ] Add carrier historical-performance comparison (delay frequency by carrier/mode)
- [ ] Test an edge case: an order ID that doesn't exist — confirm the agent says so
- [ ] **Stretch:** have the agent proactively suggest an alternate carrier or mode
- [ ] Complete `docs/responsible_ai_checklist.md`
- [ ] Log example Q&A pairs in `templates/agent_prompt_template.md`

### Midpoint Check-in (15:00–15:30)
- [ ] Report progress; confirm the revised-ETA logic is explainable, not a black box

### Demo Prep (15:30–16:30)
- [ ] Fill out `templates/presentation_template_outline.md`
- [ ] Rehearse with 2–3 real order IDs covering different delay causes

### Judging Panel (16:30–17:30)
- [ ] Present live, tracing a real order through the agent's reasoning

---

## Team 4 — Supply Chain Analyst Copilot

**Goal:** a general natural-language Q&A agent over the full dataset for non-technical analysts.

### Team Formation (11:00–11:15)
- [ ] Confirm members and SME mentor
- [ ] Assign roles: data/tools, prompting, testing, demo narrative
- [ ] Skim all six tables in `data/data_dictionary.md` — this team needs the broadest data familiarity

### Hack Session 1 (11:15–12:30)
- [ ] Set up Foundry workspace, connect from VS Code, run the smoke test
- [ ] Register `query_data` across all six tables (suppliers, products, inventory, orders, shipments, demand_forecast)
- [ ] Write a system prompt that picks the right table(s) per question and cites its source
- [ ] Get a working answer to: *"What's our total spend with High risk suppliers this year?"*

### Lunch & Networking (12:30–13:15)
- [ ] Collect 3–4 more realistic questions from your SME/stakeholders to test against

### Hack Session 2 (13:15–15:00)
- [ ] Test breadth: ask questions spanning 2+ tables (e.g. spend by supplier risk tier)
- [ ] Test an edge case: a question the data genuinely can't answer — confirm it says so instead of guessing
- [ ] **Stretch:** have the agent generate a chart or table alongside its answer
- [ ] Complete `docs/responsible_ai_checklist.md`
- [ ] Log example Q&A pairs in `templates/agent_prompt_template.md`

### Midpoint Check-in (15:00–15:30)
- [ ] Report progress; this problem statement is the hardest to keep reliable — flag any hallucination issues early

### Demo Prep (15:30–16:30)
- [ ] Fill out `templates/presentation_template_outline.md`
- [ ] Rehearse a range of question types, not just your best-case one

### Judging Panel (16:30–17:30)
- [ ] Present live and take a live question from the panel, not just your rehearsed set

---

## Team 5 — Sustainability & Cost Trade-off Agent

**Goal:** compare shipment options on cost, speed, and CO₂ to recommend the best trade-off.

### Team Formation (11:00–11:15)
- [ ] Confirm members and SME mentor
- [ ] Assign roles: data/tools, prompting, testing, demo narrative
- [ ] Review `shipments.csv` (mode, co2_kg_estimate) and `orders.csv` (total_value_gbp)

### Hack Session 1 (11:15–12:30)
- [ ] Set up Foundry workspace, connect from VS Code, run the smoke test
- [ ] Build a tool that compares shipment mode options for a given order/product
- [ ] Write a system prompt that weighs cost, speed, and CO₂ transparently (show the trade-off, don't just pick one)
- [ ] Get a working answer to: *"Compare the cost and CO2 trade-off between shipping order PO-00250 by sea vs air."*

### Lunch & Networking (12:30–13:15)
- [ ] Ask your SME how a real client would weigh cost vs sustainability — is there a standard priority?

### Hack Session 2 (13:15–15:00)
- [ ] Extend to compare across all available modes, not just two
- [ ] Test an edge case: an order with only one shipment option — does the agent handle it gracefully?
- [ ] Complete `docs/responsible_ai_checklist.md`
- [ ] Log example Q&A pairs in `templates/agent_prompt_template.md`

### Midpoint Check-in (15:00–15:30)
- [ ] Report progress; confirm the trade-off reasoning is explainable, not just a number

### Demo Prep (15:30–16:30)
- [ ] Fill out `templates/presentation_template_outline.md`
- [ ] Rehearse with 2–3 orders that produce genuinely different recommendations

### Judging Panel (16:30–17:30)
- [ ] Present live, showing the trade-off reasoning clearly, not just the final answer

---

## Every team, before you demo
- [ ] `docs/responsible_ai_checklist.md` completed
- [ ] `templates/agent_prompt_template.md` filled in (system prompt, tools, example Q&A, limitations)
- [ ] `templates/presentation_template_outline.md` followed for your 5-minute demo
- [ ] No `.env` file or credentials committed (check `.gitignore`)
- [ ] Your code/prompts pushed to your team's folder in the repo before 17:30
