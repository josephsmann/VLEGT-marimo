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
    # Lecture 2: The Evolution of Cooperation

    **VLEGT — Very Little Evolutionary Game Theory**
    *Richard McElreath*

    [YouTube Lecture](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk) |
    [Lecture Notes (PDF)](https://github.com/rmcelreath/VLEGT/blob/main/2_cooperation.pdf)

    ---

    ## Key Concepts
    - The Prisoner's Dilemma
    - Repeated games and the shadow of the future
    - Tit-for-Tat and reciprocity
    - When does cooperation evolve?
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
    ## The Prisoner's Dilemma

    | | Cooperate | Defect |
    |---|---|---|
    | **Cooperate** | R, R | S, T |
    | **Defect** | T, S | P, P |

    Classic ordering: **T > R > P > S** and **2R > T + S**

    - **T** = Temptation to defect
    - **R** = Reward for mutual cooperation
    - **S** = Sucker's payoff
    - **P** = Punishment for mutual defection
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Strategies

    - **TFT (Tit-for-Tat)**: Cooperate on the first round, then copy whatever the opponent did last round. Simple, retaliatory, and forgiving.
    - **ALLD (Always Defect)**: Defect every round, no matter what. The "rational" choice in a one-shot game.

    The key question is: _can TFT invade a population of ALLD?_ This depends on the **shadow of the future** — if the probability $w$ of another round is high enough, the long-term gains from mutual cooperation outweigh the short-term temptation to defect.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### The critical threshold $w^*$

    $w^*$ is the minimum probability of another round needed for TFT to invade a population of ALLD.

    Compare the total payoffs when playing against TFT:

    - **TFT vs TFT**: cooperate every round → $R + wR + w^2R + \cdots = \frac{R}{1-w}$
    - **ALLD vs TFT**: defect against a cooperator on round 1, then mutual defection forever → $T + wP + w^2P + \cdots = T + \frac{wP}{1-w}$

    TFT invades when its payoff exceeds ALLD's:

    $$\frac{R}{1-w} > T + \frac{wP}{1-w}$$

    Rearranging:

    $$w > \frac{T - R}{T - P} = w^*$$

    When $w > w^*$, the long-term gains from mutual cooperation outweigh the one-shot temptation to defect.
    """)
    return


@app.cell
def _(mo):
    T_slider = mo.ui.slider(2, 10, value=5, step=0.5, label="T (temptation)")
    R_slider = mo.ui.slider(1, 8, value=3, step=0.5, label="R (reward)")
    P_slider = mo.ui.slider(0, 5, value=1, step=0.5, label="P (punishment)")
    S_slider = mo.ui.slider(-5, 2, value=0, step=0.5, label="S (sucker)")
    w_slider = mo.ui.slider(
        0, 1, value=0.95, step=0.01, label="w (prob. of next round)"
    )
    y_max_slider = mo.ui.slider(20, 500, value=100, step=10, label="Y-axis max")
    mo.vstack([T_slider, R_slider, P_slider, S_slider, w_slider, y_max_slider])
    return P_slider, R_slider, S_slider, T_slider, w_slider, y_max_slider


@app.cell
def _(P_slider, R_slider, S_slider, T_slider, np, plt, w_slider, y_max_slider):
    T = T_slider.value
    R = R_slider.value
    P = P_slider.value
    S = S_slider.value

    # Shadow of the future: probability of another round
    w_range_a = np.linspace(0, 1, 200)

    # TFT vs ALLD: TFT invades when w > (T - R) / (T - P)
    if T != P:
        w_crit = (T - R) / (T - P)
    else:
        w_crit = None

    # Payoff to TFT vs TFT: R / (1 - w)
    # Payoff to ALLD vs ALLD: P / (1 - w)
    # Payoff to ALLD vs TFT: T + w*P/(1-w)
    # Payoff to TFT vs ALLD: S + w*P/(1-w)
    V_tft_tft_a = R / (1 - w_range_a + 1e-10)
    V_alld_alld_a = P / (1 - w_range_a + 1e-10)
    V_alld_tft_a = T + w_range_a * P / (1 - w_range_a + 1e-10)
    V_tft_alld_a = S + w_range_a * P / (1 - w_range_a + 1e-10)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(
        w_range_a,
        V_tft_tft_a,
        label="TFT vs TFT (mutual cooperation)",
        color="steelblue",
        linewidth=2,
    )
    ax.plot(
        w_range_a,
        V_alld_alld_a,
        label="ALLD vs ALLD (mutual defection)",
        color="firebrick",
        linewidth=2,
    )
    ax.plot(
        w_range_a,
        V_alld_tft_a,
        label="ALLD vs TFT (exploit then punish)",
        color="darkorange",
        linewidth=2,
        linestyle="--",
    )
    ax.plot(
        w_range_a,
        V_tft_alld_a,
        label="TFT vs ALLD (sucker then punish)",
        color="purple",
        linewidth=2,
        linestyle="--",
    )

    if w_crit is not None and 0 < w_crit < 1:
        _idx = np.argmin(np.abs(w_range_a - w_crit))
        ax.axvline(w_crit, color="gray", linestyle="--", alpha=0.5)
        ax.plot(w_crit, V_tft_tft_a[_idx], "ko", markersize=8, zorder=5)
        ax.annotate(
            f"w* = {w_crit:.2f}",
            xy=(w_crit, V_tft_tft_a[_idx]),
            fontsize=11,
            xytext=(w_crit + 0.05, V_tft_tft_a[_idx] * 1.1),
            arrowprops=dict(arrowstyle="->"),
        )

    w = w_slider.value
    ax.axvline(
        w, color="green", linestyle=":", alpha=0.8, label=f"current w = {w}"
    )

    ax.set_xlabel("Probability of next round (w)", fontsize=12)
    ax.set_ylabel("Expected total payoff", fontsize=12)
    ax.set_title("Shadow of the Future: When Can Cooperation Invade?", fontsize=14)
    ax.legend(fontsize=11)
    ax.set_xlim(0, 0.99)
    ax.set_ylim(-10, y_max_slider.value)
    fig.tight_layout()
    fig
    return P, R, S, T


@app.cell(hide_code=True)
def _(P, R, S, T, plt):
    _n_rounds = 8
    _matchups_d = {
        "TFT vs TFT": (["C"] * _n_rounds, ["C"] * _n_rounds),
        "ALLD vs ALLD": (["D"] * _n_rounds, ["D"] * _n_rounds),
        "ALLD vs TFT": (["D"] * _n_rounds, ["C"] + ["D"] * (_n_rounds - 1)),
        "TFT vs ALLD": (["C"] + ["D"] * (_n_rounds - 1), ["D"] * _n_rounds),
    }

    _payoff_labels_d = {
        "TFT vs TFT": ([f"R={R}"] * _n_rounds, [f"R={R}"] * _n_rounds),
        "ALLD vs ALLD": ([f"P={P}"] * _n_rounds, [f"P={P}"] * _n_rounds),
        "ALLD vs TFT": (
            [f"T={T}"] + [f"P={P}"] * (_n_rounds - 1),
            [f"S={S}"] + [f"P={P}"] * (_n_rounds - 1),
        ),
        "TFT vs ALLD": (
            [f"S={S}"] + [f"P={P}"] * (_n_rounds - 1),
            [f"T={T}"] + [f"P={P}"] * (_n_rounds - 1),
        ),
    }

    _colors_d = {"C": "#4a9eda", "D": "#e05555"}
    _labels = list(_matchups_d.keys())

    fig3, axes3_a = plt.subplots(4, 1, figsize=(8, 6), gridspec_kw={"hspace": 0.6})

    for _ax, _label in zip(axes3_a, _labels):
        _p1_actions, _p2_actions = _matchups_d[_label]
        _p1_payoffs, _p2_payoffs = _payoff_labels_d[_label]

        for _j in range(_n_rounds):
            # Player 1 (top row)
            _ax.add_patch(
                plt.Rectangle(
                    (_j, 0.5),
                    0.9,
                    0.4,
                    color=_colors_d[_p1_actions[_j]],
                    alpha=0.8,
                )
            )
            _ax.text(
                _j + 0.45,
                0.7,
                f"{_p1_actions[_j]}\n{_p1_payoffs[_j]}",
                ha="center",
                va="center",
                fontsize=7,
                fontweight="bold",
            )
            # Player 2 (bottom row)
            _ax.add_patch(
                plt.Rectangle(
                    (_j, 0.0),
                    0.9,
                    0.4,
                    color=_colors_d[_p2_actions[_j]],
                    alpha=0.8,
                )
            )
            _ax.text(
                _j + 0.45,
                0.2,
                f"{_p2_actions[_j]}\n{_p2_payoffs[_j]}",
                ha="center",
                va="center",
                fontsize=7,
                fontweight="bold",
            )

        _ax.set_xlim(-0.3, _n_rounds + 0.5)
        _ax.set_ylim(-0.1, 1.05)
        _ax.set_yticks([0.2, 0.7])
        _ax.set_yticklabels(["Player 2", "Player 1"], fontsize=8)
        _ax.set_xticks([_j + 0.45 for _j in range(_n_rounds)])
        _ax.set_xticklabels([f"R{_j + 1}" for _j in range(_n_rounds)], fontsize=7)
        _ax.set_title(_label, fontsize=10, fontweight="bold", loc="left")
        _ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
        _ax.tick_params(length=0)

    fig3.suptitle(
        "Round-by-Round Choices & Payoffs", fontsize=13, fontweight="bold", y=1.02
    )
    fig3.tight_layout()
    fig3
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
