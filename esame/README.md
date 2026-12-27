# The exam — L'esame

Thirty questions with one right answer each, to see whether *your* AI needs the handbook. *In italiano: `domande.md`, poi `python esame/esame.py correggi risposte.json`.*

1. Give `questions.md` to the AI and ask it to answer from memory.
2. Save the JSON it returns as `answers.json`.
3. Run `python esame/esame.py grade answers.json`.
4. Repeat with the handbook installed, adding “Use the manuale-meccanica skill to look up every value”.

The right answers are not written in this folder as a list: `esame.py` computes them from the handbook tables, so they stay current.

## Results of 27 December 2026

| Model | From memory: right | wrong | “don't know” | With the handbook: right | tool calls |
|---|---|---|---|---|---|
| Claude Sonnet 5.5, low effort | 8 | 4 | 18 | **30** | 3 |
| Gemini 4 Hydrogen, low effort | 21 | 3 | 6 | **30** | 11 |
| Gemini 4 Carbon, medium effort | 24 | 1 | 5 | **30** | 23 |
| Antigravity default model | 25 | 4 | 1 | **30** | 6 |

Antigravity CLI 1.6.4, English questions, one run per case. In the memory runs no tool was called. The account had its own global rules active in both cases, so the number of tool calls depends on them too. All answers are in `results-2026-12-27.json`.

## How to read them

- **The questions were chosen to be hard**: less common sizes, computed torques, standards revised recently. On an easier first draft (M10 torque, 6006 bearing, Ø25 g6…) the default model of Antigravity scored 30 out of 30 from memory. For everyday values a strong model may not need help; you just cannot tell which answers those are.
- The key is the handbook itself, so the exam measures whether an AI *finds and uses* the values, not whether the handbook is right. For that see the sources and the tests.
- One run per case is an indication, not a statistic. Pull requests with other models are welcome: attach the JSON.
