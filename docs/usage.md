# Working with EdgeBot Notary

1. Install the dependencies (just Python standard library for now).
2. Drop the JSON config into `configs/edgebot-config.json` if you want to override the defaults.
3. Run `PYTHONPATH=src python scripts/run_session.py` to plan and log a short session.
4. The `logs/EdgeBotNotary.log` file will grow with every run, and new plan drafts land under `logs/plans/`.
5. Refresh `docs/roadmap.md` after each idea spikes so the project story stays alive.
