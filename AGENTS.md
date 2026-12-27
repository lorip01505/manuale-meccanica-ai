# Manuale di meccanica — for AI agents

This repository is a mechanical engineering handbook that AI agents consult and check themselves against. The skill lives in `skills/manuale-meccanica/`.

- **To answer a question**: read `skills/manuale-meccanica/SKILL.md` first. It holds the rules and the commands. Every sheet and command exists in Italian and in English.
- **To change the repository**: read `CONTRIBUTING.md`. Numbers live only in `skills/manuale-meccanica/dati/*.csv`; the tables inside the sheets and the indexes are generated. After any change run `python skills/manuale-meccanica/manuale.py index` and `python -m unittest discover -s tests`.
- Never add text copied from a standard or from a printed handbook. Never commit the `locale/` folder: it holds the owner's private data.
