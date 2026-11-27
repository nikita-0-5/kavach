# Kavach

Voice-first safety companion for elders living alone.

## Run
docker compose up --build

Then open http://localhost:3000 (elder screen) and http://localhost:3000/family (family dashboard).
No API keys are needed. The emergency classifier is rule-based. Copy `.env.example` to `.env` only if you add an AI key (LLM_API_KEY, currently optional and unused).

## Notes
- Speech recognition uses the browser (use Chrome). If the microphone is unavailable, use the demo buttons on the elder screen.
- Ambulance calls are simulated. No real call is placed.
