# VLEGT — Very Little Evolutionary Game Theory (Marimo Notebooks)

Interactive marimo notebooks working through Richard McElreath's
[VLEGT lecture series](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk).

Five 2-hour chalk-talk lectures on evolutionary game theory — no calculus required.

## Lectures

| # | Topic | Notebook | Lecture Notes |
|---|-------|----------|---------------|
| 1 | The Evolution of Conflict | `01_conflict.py` | [PDF](https://github.com/rmcelreath/VLEGT/blob/main/1_conflict.pdf) |
| 2 | The Evolution of Cooperation | `02_cooperation.py` | [PDF](https://github.com/rmcelreath/VLEGT/blob/main/2_cooperation.pdf) |
| 3 | The Evolution of Relationships | `03_relationships.py` | [PDF](https://github.com/rmcelreath/VLEGT/blob/main/3_relationships.pdf) |
| 4 | The Evolution of Families | `04_families.py` | [PDF](https://github.com/rmcelreath/VLEGT/blob/main/4_families.pdf) |
| 5 | The Evolution of Societies | `05_societies.py` | [PDF](https://github.com/rmcelreath/VLEGT/blob/main/5_societies.pdf) |

## Setup

```bash
cd ~/dev/Github/VLEGT-marimo
source .venv/bin/activate
marimo edit 01_conflict.py
```

## Dependencies

- marimo, numpy, scipy, matplotlib, sympy (all in .venv)
