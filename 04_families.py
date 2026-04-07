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
    # Lecture 4: The Evolution of Families

    **VLEGT — Very Little Evolutionary Game Theory**
    *Richard McElreath*

    [YouTube Lecture](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk) |
    [Lecture Notes (PDF)](https://github.com/rmcelreath/VLEGT/blob/main/4_families.pdf)

    ---

    ## Key Concepts
    - Hamilton's Rule and kin selection
    - Parent-offspring conflict (Trivers)
    - Sibling rivalry
    - Relatedness and inclusive fitness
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
    ## Hamilton's Rule

    An altruistic act evolves when:

    $$r \cdot b > c$$

    where:
    - $r$ = relatedness between actor and recipient
    - $b$ = fitness benefit to recipient
    - $c$ = fitness cost to actor

    Common relatedness values:
    - Parent–offspring: $r = 0.5$
    - Full siblings: $r = 0.5$
    - Half siblings: $r = 0.25$
    - Cousins: $r = 0.125$
    """)
    return


@app.cell
def _(mo):
    r_slider = mo.ui.slider(0, 1, value=0.5, step=0.05, label="r (relatedness)")
    b_slider = mo.ui.slider(1, 20, value=10, step=1, label="b (benefit to recipient)")
    mo.vstack([r_slider, b_slider])
    return b_slider, r_slider


@app.cell
def _(b_slider, np, plt, r_slider):
    _r = r_slider.value
    _b = b_slider.value

    _c_range = np.linspace(0, 15, 200)

    # Hamilton's threshold: altruism favoured when c < r*b
    _threshold = _r * _b

    _fig, _ax = plt.subplots(figsize=(8, 5))
    _ax.fill_between(_c_range, 0, 1, where=_c_range < _threshold,
                      color="steelblue", alpha=0.3, label="Altruism favoured")
    _ax.fill_between(_c_range, 0, 1, where=_c_range >= _threshold,
                      color="firebrick", alpha=0.3, label="Altruism disfavoured")
    _ax.axvline(_threshold, color="black", linewidth=2, linestyle="--")
    _ax.annotate(f"r·b = {_threshold:.1f}",
                 xy=(_threshold, 0.5), xytext=(_threshold + 1, 0.7),
                 arrowprops=dict(arrowstyle="->"), fontsize=13)

    _ax.set_xlabel("Cost to actor (c)", fontsize=12)
    _ax.set_ylabel("", fontsize=12)
    _ax.set_yticks([])
    _ax.set_title(f"Hamilton's Rule: r={_r}, b={_b}", fontsize=14)
    _ax.legend(fontsize=11, loc="upper right")
    _ax.set_xlim(0, 15)
    _fig.tight_layout()
    plt.gca()
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Parent-Offspring Conflict

    Parents are equally related to all offspring ($r = 0.5$).
    But each offspring values itself ($r = 1$) more than its siblings ($r = 0.5$).

    This asymmetry in relatedness creates a **zone of conflict** over
    parental investment — offspring want more than the parent's optimum.
    """)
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
