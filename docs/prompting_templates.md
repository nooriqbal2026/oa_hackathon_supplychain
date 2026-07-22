# Agent Prompting Templates

Use these as a starting point — adapt the instructions to your chosen problem
statement. Keep the structure (role, context, tools, constraints, output format);
it's what makes an agent's behaviour predictable and easy to demo.

## 1. Agent system-prompt skeleton

```
You are a supply chain analyst copilot for Capgemini Invent.

CONTEXT
- You have access to structured data: suppliers, products, inventory, orders,
  shipments, and demand forecasts (see data_dictionary.md).
- Users are supply chain / procurement analysts. Assume they know the domain but
  not the underlying data structure.

TOOLS
- query_data(table, filters): returns rows from the named CSV/table.
- (add any additional tools your team builds, e.g. calculate_reorder,
  estimate_delay)

INSTRUCTIONS
1. Always ground your answer in the data — cite the specific rows/fields used.
2. If the data doesn't support a confident answer, say so rather than guessing.
3. Keep answers concise: a direct answer first, then the supporting evidence.
4. Flag any assumption you had to make explicitly.

OUTPUT FORMAT
- Lead with a one-sentence answer.
- Follow with a short bullet list of supporting evidence.
- If relevant, suggest one concrete next action.
```

## 2. Example user prompts to test with
- "Which three suppliers carry the most delivery risk for our Electronics category right now?"
- "Will product PRD-0032 stock out in the next month at warehouse WH-LON?"
- "Why was order PO-00184 delayed, and when will it now arrive?"
- "What's our total spend with High risk suppliers so far this year?"
- "Compare the cost and CO2 trade-off between shipping order PO-00250 by sea vs air."

## 3. Grounding / anti-hallucination pattern
When wiring the agent to your data, prefer **retrieval-then-reason**:
1. Agent calls a tool to pull the exact rows it needs.
2. Agent reasons only over the returned rows (pass them back into context).
3. Agent states which rows/fields supported its conclusion.

Avoid asking the model to "remember" the dataset from a single large upload — for a
one-day hackathon, function-calling/tool-use against the CSVs (or a lightweight
DataFrame/SQL tool) will be far more reliable than long-context recall.

## 4. Responsible AI reminders while prompting
- Don't ask the agent to fabricate supplier names, contacts or figures not present
  in the dataset.
- If your agent drafts communications (e.g. a supplier email), keep a human-in-the-
  loop review step before anything would be "sent" in a real scenario.
- Log the tool calls and evidence your agent used — this is what you'll show
  judges to prove the answer isn't a hallucination.
