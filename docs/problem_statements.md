# Problem Statements

Each group of 3–5 picks ONE problem statement (or proposes a variant, agreed with a
facilitator before 11am). All problems use the same dataset in `/data`, so groups can
compare approaches at the end of the day.

## 1. Supplier Risk Copilot
Build an agent that a category manager can ask questions like *"Which suppliers are
most at risk of missing our Q3 electronics orders?"* The agent should reason over
`suppliers.csv` and `orders.csv`, combine on-time delivery %, risk tier and recent
delay patterns, and return a ranked list with a plain-English justification.

**Stretch:** have the agent draft a mitigation email to the supplier.

## 2. Stockout Early-Warning Agent
Build an agent that scans `inventory.csv`, `demand_forecast.csv` and `products.csv`
to flag products likely to stock out in the next 4 weeks, and recommend a reorder
quantity using `reorder_point` / `reorder_qty`.

**Stretch:** have the agent draft a purchase order summary ready for approval.

## 3. Shipment Delay Investigator
Build an agent that, given an `order_id`, traces it through `shipments.csv`,
explains the likely cause of a delay (mode, carrier, historical carrier performance),
and estimates a revised delivery date.

**Stretch:** have the agent proactively suggest an alternate carrier or mode.

## 4. Supply Chain Q&A / Analyst Copilot
Build a natural-language agent over the full dataset that a non-technical analyst can
ask ad hoc questions of — e.g. *"What's our total spend with High risk suppliers this
year?"* — and get back a correct, well-formatted answer with the underlying numbers.

**Stretch:** have the agent generate a short chart or table alongside its answer.

## 5. Sustainability & Cost Trade-off Agent
Build an agent that, for a given product or order, compares shipment options using
`shipments.csv` (`co2_kg_estimate`, `mode`) against `total_value_gbp`, and recommends
the best trade-off between cost, speed and carbon impact.

---

### Ground rules for every team
- Use the shared dataset in `/data` — do not bring in real client data.
- Your agent must be able to explain **why** it reached an answer, not just state it.
- Cite which fields/rows of the dataset informed the answer.
- Keep prompts and any generated code in your team folder for the final push to the repo.
