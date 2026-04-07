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
    # Lecture 3: The Evolution of Relationships

    **VLEGT — Very Little Evolutionary Game Theory**
    *Richard McElreath*

    [YouTube Lecture](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk) |
    [Lecture Notes (PDF)](https://github.com/rmcelreath/VLEGT/blob/main/3_relationships.pdf)

    ---

    ## Key Concepts
    - Biological markets and partner choice
    - Commitment and pair-bonding models
    - Repeated interactions with partner switching
    - When do long-term relationships evolve?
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
    ## Partner Choice and Biological Markets

    When individuals can choose partners, the dynamics change
    fundamentally from forced random encounters.

    Key question: how does **outside option** (ability to leave)
    shape the evolution of cooperative relationships?
    """)
    return


@app.cell
def _(mo):
    benefit_slider = mo.ui.slider(1, 10, value=5, step=0.5, label="b (benefit of cooperation)")
    cost_slider = mo.ui.slider(0.5, 8, value=2, step=0.5, label="c (cost of cooperation)")
    outside_slider = mo.ui.slider(0, 5, value=1, step=0.25, label="w₀ (outside option payoff)")
    mo.vstack([benefit_slider, cost_slider, outside_slider])
    return benefit_slider, cost_slider, outside_slider


@app.cell
def _(benefit_slider, cost_slider, np, outside_slider, plt):
    _b = benefit_slider.value
    _c = cost_slider.value
    _w0 = outside_slider.value

    _q = np.linspace(0, 1, 200)

    # Payoff from staying in relationship with partner who cooperates with prob q
    _W_stay = _q * (_b - _c) + (1 - _q) * (-_c)

    # Outside option: leave and get w0
    _W_leave = np.full_like(_q, _w0)

    _fig, _ax = plt.subplots(figsize=(8, 5))
    _ax.plot(_q, _W_stay, label="Stay (partner quality q)", color="steelblue", linewidth=2)
    _ax.plot(_q, _W_leave, label=f"Leave (outside option = {_w0})", color="firebrick",
             linewidth=2, linestyle="--")

    # Threshold: stay when W_stay > W_leave
    _q_thresh = (_w0 + _c) / _b if _b > 0 else 1
    if 0 < _q_thresh < 1:
        _ax.axvline(_q_thresh, color="gray", linestyle=":", alpha=0.7)
        _ax.annotate(f"q* = {_q_thresh:.2f}",
                     xy=(_q_thresh, _w0), xytext=(_q_thresh + 0.08, _w0 + 0.5),
                     arrowprops=dict(arrowstyle="->"), fontsize=11)

    _ax.set_xlabel("Partner quality (q = prob. cooperate)", fontsize=12)
    _ax.set_ylabel("Expected payoff", fontsize=12)
    _ax.set_title("Stay or Leave? Partner Choice Model", fontsize=14)
    _ax.legend(fontsize=11)
    _ax.set_xlim(0, 1)
    _fig.tight_layout()
    plt.gca()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Notes & Questions

    *Add your notes from the lecture here...*

    ### Key takeaways:
    -

    ### Questions:
    -
    """)
    return


if __name__ == "__main__":
    app.run()
