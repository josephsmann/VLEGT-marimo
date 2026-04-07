# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Interactive marimo notebooks accompanying Richard McElreath's [VLEGT (Very Little Evolutionary Game Theory)](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk) lecture series. Five notebooks (`01_conflict.py` through `05_societies.py`) each correspond to one lecture.

## Commands

```bash
# Run a notebook interactively
marimo edit 01_conflict.py

# Run as a read-only app
marimo run 01_conflict.py

# Lint/fix a notebook
marimo check --fix 01_conflict.py
```

## Dependencies

Managed via inline PEP 723 script metadata (`# /// script` blocks at the top of each notebook). Core deps: marimo, numpy, scipy, matplotlib, sympy. A local `.venv` is pre-configured.

## Architecture

Each `.py` file is a self-contained marimo notebook. There is no shared library code — notebooks are independent. Cells use `@app.cell` decorators and follow marimo's reactive DAG model (no variable redeclaration across cells, last expression auto-displays).

### Notebook pattern

1. Import cell (`marimo as mo`, `numpy`, `matplotlib`)
2. Markdown cells explaining the game-theoretic model
3. Interactive UI sliders for model parameters (e.g., resource value V, cost C)
4. Plotting cells that react to slider values
5. Notes/questions cell for lecture annotations
