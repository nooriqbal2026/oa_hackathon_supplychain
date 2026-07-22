# Setup Guide — Azure AI Foundry + VS Code

Complete this **before hackathon day** (allow 20–30 minutes). Bring a laptop with admin
rights to install VS Code extensions.

## 1. Access
- [ ] Confirm you have a login to the Capgemini Azure AI Foundry workspace (request
      access from the hackathon organiser at least 3 working days before the event).
- [ ] Confirm you can sign in at https://ai.azure.com and see the shared hackathon
      project/workspace.

## 2. Install VS Code + extensions
- [ ] Install [Visual Studio Code](https://code.visualstudio.com/)
- [ ] Install the **Azure AI Foundry** extension (VS Code Marketplace)
- [ ] Install the **Python** extension
- [ ] Install the **Jupyter** extension
- [ ] Sign in to Azure inside VS Code (`Azure: Sign In` from the command palette)

## 3. Local environment
```bash
git clone <this-repo-url>
cd supply-chain-agent-hackathon
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r code_templates/requirements.txt
```

## 4. Connect to your Foundry Agent Service project
- [ ] In the Foundry portal, create (or join) an **Agent** under the shared hackathon
      project.
- [ ] Copy your **project connection string / endpoint** and **deployment name**
      into a local `.env` file (never commit this file — see `.gitignore`).

```
AI_FOUNDRY_PROJECT_ENDPOINT=<your-endpoint>
AI_FOUNDRY_MODEL_DEPLOYMENT=<your-deployment-name>
```

## 5. Smoke test
Run the starter script to confirm your setup works end to end:
```bash
python code_templates/starter_agent.py --smoke-test
```
You should see a short response printed to the console. If it fails, check with a
facilitator before the working session starts — don't lose hackathon time to setup
issues.

## 6. Useful links
- Azure AI Foundry docs: https://learn.microsoft.com/azure/ai-foundry/
- Azure AI Foundry Agent Service docs: https://learn.microsoft.com/azure/ai-foundry/agents/
- VS Code Azure AI Foundry extension: https://marketplace.visualstudio.com (search "Azure AI Foundry")
- Responsible AI in Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry/responsible-ai/

> Links point to Microsoft's live documentation — check them nearer the date, as
> Foundry's UI and extension names evolve quickly.
