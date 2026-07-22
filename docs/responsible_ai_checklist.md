# Responsible AI Validation Checklist

Complete this with your team before your final demo. Judges will ask about at least
one item on this list.

- [ ] **Grounding:** Does the agent cite the specific data (rows/fields) behind each
      answer, rather than asserting facts unprompted?
- [ ] **Hallucination check:** Have you tested at least one question the data
      *cannot* answer, and confirmed the agent says so instead of guessing?
- [ ] **Bias/fairness:** If the agent ranks or scores suppliers/products, is the
      logic transparent and explainable, not a black box?
- [ ] **Human in the loop:** If the agent drafts an action (email, PO, escalation),
      is there a clear "review before send" step rather than full autonomy?
- [ ] **Data handling:** Only the shared synthetic dataset was used — no real client
      or personal data was entered into prompts or tools.
- [ ] **Transparency:** Can a non-technical user tell, from the output, that this is
      an AI-generated answer and understand its confidence/limits?
- [ ] **Security:** No API keys, credentials or `.env` files committed to the repo
      (check `.gitignore` before pushing).

This maps to Capgemini's and Microsoft's responsible AI principles — see
https://learn.microsoft.com/azure/ai-foundry/responsible-ai/ for the full framework.
