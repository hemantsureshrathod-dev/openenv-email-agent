# Email Triage OpenEnv

## Description
This environment simulates a real-world customer support system where an AI agent processes emails.

## Observation Space
- Email text
- Customer sentiment

## Action Space
- Category
- Priority
- Response

## Tasks
1. Identify sentiment (easy)
2. Assign correct priority (medium)
3. Generate appropriate response (hard)

## Reward Function
- High priority for angry customers
- Refund handling accuracy
- Apology tone detection

## Run Instructions
```bash
python run_agent.py

