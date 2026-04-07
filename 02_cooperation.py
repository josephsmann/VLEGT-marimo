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


@app.cell
def _(mo):
    T_slider = mo.ui.slider(2, 10, value=5, step=0.5, label="T (temptation)")
    R_slider = mo.ui.slider(1, 8, value=3, step=0.5, label="R (reward)")
    P_slider = mo.ui.slider(0, 5, value=1, step=0.5, label="P (punishment)")
    S_slider = mo.ui.slider(-5, 2, value=0, step=0.5, label="S (sucker)")
    w_slider = mo.ui.slider(0, 1, value=0.95, step=0.01, label="w (prob. of next round)")
    mo.vstack([T_slider, R_slider, P_slider, S_slider, w_slider])
    return P_slider, R_slider, S_slider, T_slider, w_slider


@app.cell
def _(P_slider, R_slider, S_slider, T_slider, np, plt, w_slider):
    T = T_slider.value
    R = R_slider.value
    P = P_slider.value
    S = S_slider.value

    # Shadow of the future: probability of another round
    w_range = np.linspace(0, 1, 200)

    # TFT vs ALLD: TFT invades when w > (T - R) / (T - P)
    if T != P:
        w_crit = (T - R) / (T - P)
    else:
        w_crit = None

    # Payoff to TFT vs TFT: R / (1 - w)
    # Payoff to ALLD vs ALLD: P / (1 - w)
    # Payoff to TFT vs ALLD: S + w*P/(1-w)
    # Payoff to ALLD vs TFT: T + w*P/(1-w)

    V_tft_tft = R / (1 - w_range + 1e-10)
    V_alld_alld = P / (1 - w_range + 1e-10)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(w_range, V_tft_tft, label="TFT vs TFT", color="steelblue", linewidth=2)
    ax.plot(w_range, V_alld_alld, label="ALLD vs ALLD", color="firebrick", linewidth=2)

    if w_crit is not None and 0 < w_crit < 1:
        ax.axvline(w_crit, color="gray", linestyle="--", alpha=0.7)
        ax.annotate(f"w* = {w_crit:.2f}",
                    xy=(w_crit, V_tft_tft[100]), fontsize=11,
                    xytext=(w_crit + 0.05, V_tft_tft[100]),
                    arrowprops=dict(arrowstyle="->"))

    w = w_slider.value
    ax.axvline(w, color="green", linestyle=":", alpha=0.8, label=f"current w = {w}")

    ax.set_xlabel("Probability of next round (w)", fontsize=12)
    ax.set_ylabel("Expected total payoff", fontsize=12)
    ax.set_title("Shadow of the Future: When Can Cooperation Invade?", fontsize=14)
    ax.legend(fontsize=11)
    ax.set_xlim(0, 0.99)
    ax.set_ylim(0, max(V_tft_tft[150], V_alld_alld[150]) * 1.2)
    fig.tight_layout()
    fig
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
