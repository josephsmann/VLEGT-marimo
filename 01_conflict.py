# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo>=0.22.4",
#     "matplotlib==3.10.8",
#     "numpy==2.4.4",
# ]
# ///

import marimo

__generated_with = "0.22.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""
    # Lecture 1: The Evolution of Conflict

    **VLEGT — Very Little Evolutionary Game Theory**
    *Richard McElreath*

    [YouTube Lecture](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk) |
    [Lecture Notes (PDF)](https://github.com/rmcelreath/VLEGT/blob/main/1_conflict.pdf)

    ---

    ## Key Concepts
    - Why model strategic interaction?
    - Evolutionary stability
    - The Hawk-Dove game
    - Mixed strategies and Nash equilibria
    """)
    return


@app.cell
def _():
    import numpy as np
    import matplotlib.pyplot as plt

    return np, plt


@app.cell
def _(mo):
    mo.md(r"""
    ## The Hawk-Dove Game

    Two strategies competing over a resource of value **V**:
    - **Hawk**: escalate, fight for the resource
    - **Dove**: display, retreat if opponent escalates

    Cost of losing a fight: **C**

    The *average* effect of an interaction:

    | | opponent Hawk | opponent Dove |
    |---|---|---|
    | focus **Hawk** | (V-C)/2 | V |
    | focus **Dove** | 0 | V/2 |
    """)
    return


@app.cell
def _(mo):
    V_slider = mo.ui.slider(1, 10, value=4, step=0.5, label="V (resource value)")
    C_slider = mo.ui.slider(1, 20, value=8, step=0.5, label="C (cost of fighting)")
    mo.vstack([V_slider, C_slider])
    return C_slider, V_slider


@app.cell
def _(C_slider, V_slider, np, plt):
    V = V_slider.value
    C = C_slider.value

    # Frequency of hawks (p)
    p = np.linspace(0, 1, 200)

    # Expected fitness of Hawk: p*(V-C)/2 + (1-p)*V
    W_hawk = p * (V - C) / 2 + (1 - p) * V

    # Expected fitness of Dove: p*0 + (1-p)*V/2
    W_dove = (1 - p) * V / 2

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(p, W_hawk, label="Hawk fitness", color="firebrick", linewidth=2)
    ax.plot(p, W_dove, label="Dove fitness", color="steelblue", linewidth=2)

    # ESS: p* = V/C (when V < C)
    if V < C:
        p_star = V / C
        W_star = (1 - p_star) * V / 2
        ax.axvline(p_star, color="gray", linestyle="--", alpha=0.7)
        ax.plot(p_star, W_star, "ko", markersize=8)
        ax.annotate(f"ESS: p* = V/C = {p_star:.2f}",
                    xy=(p_star, W_star), xytext=(p_star + 0.1, W_star + 0.5),
                    arrowprops=dict(arrowstyle="->"), fontsize=11)

    ax.set_xlabel("Proportion of Hawks (p)", fontsize=12)
    ax.set_ylabel("Expected Fitness", fontsize=12)
    ax.set_title(f"Hawk-Dove Game (V={V}, C={C})", fontsize=14)
    ax.legend(fontsize=11)
    ax.set_xlim(0, 1)
    fig.tight_layout()
    fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Notes & Questions

    - 9:07 there is an non-divisible resource that has value.
    - so the population can be all hawks ($p=1$), all doves ($p=0$), or a mix . The ESS is the mix where the fitness of hawks and doves are equal.
    - We can't recognise the species except by behaviour
    - In H-H interaction: Winner gets $V$, loser gets $-C$
    - but we multiply by $0.5$ because the fight is a 50-50 chance for each hawk to win, so the expected payoff is the average of winning and losing outcomes.
    - in H-D, the hawk gets the full resource value $V$ because it escalates and wins, while the dove gets nothing because it retreats.
    - in D-D, the winner gets $V$ and the loser gets $0$. but again we multiply by $0.5$ because each dove has an equal chance of winning the display, so the expected payoff is the average of winning and losing outcomes.
    -
    ### Key takeaways:
    -

    ### Questions:
    -
    """)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
