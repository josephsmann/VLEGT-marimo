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
    p_a = np.linspace(0, 1, 200)

    # Expected fitness of Hawk: p*(V-C)/2 + (1-p)*V
    W_hawk_a = p_a * (V - C) / 2 + (1 - p_a) * V

    # Expected fitness of Dove: p*0 + (1-p)*V/2
    W_dove_a = (1 - p_a) * V / 2

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(p_a, W_hawk_a, label="Hawk fitness", color="firebrick", linewidth=2)
    ax.plot(p_a, W_dove_a, label="Dove fitness", color="steelblue", linewidth=2)

    # ESS: p* = V/C (when V < C)
    if V < C:
        p_star = V / C
        W_star = (1 - p_star) * V / 2
        ax.axvline(p_star, color="gray", linestyle="--", alpha=0.7)
        ax.plot(p_star, W_star, "ko", markersize=8)
        ax.annotate(
            f"ESS: p* = V/C = {p_star:.2f}",
            xy=(p_star, W_star),
            xytext=(p_star + 0.1, W_star + 0.5),
            arrowprops=dict(arrowstyle="->"),
            fontsize=11,
        )

    ax.set_xlabel("Proportion of Hawks (p)", fontsize=12)
    ax.set_ylabel("Expected Fitness", fontsize=12)
    ax.set_title(f"Hawk-Dove Game (V={V}, C={C})", fontsize=14)
    ax.legend(fontsize=11)
    ax.set_xlim(0, 1)
    fig.tight_layout()
    fig
    return C, V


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


    ### Key takeaways:
    -

    ### Questions:
    -
    """)
    return


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Probabilistic Simulation

    The analytical ESS tells us _where_ the equilibrium is, but how does a population actually _get there_?

    This simulation runs a finite population of Hawks and Doves through repeated random pairings. Each generation:
    1. Individuals are randomly paired for contests
    2. Payoffs accumulate as fitness
    3. The next generation is sampled proportional to fitness (selection)

    Watch how the Hawk frequency converges to the ESS prediction $p^* = V/C$.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### How the simulation works

    Each generation:

    1. A population of $N$ individuals is assigned strategies — Hawk or Dove — based on the current frequencies
    2. Individuals are randomly paired for contests. Each individual starts with a baseline fitness of $C + 1$
    3. Contest outcomes are resolved stochastically according to the payoff matrix:
       - **Hawk vs Hawk**: a coin flip decides the winner — winner gains $V$, loser pays $C$
       - **Hawk vs Dove**: the hawk takes $V$, the dove retreats with nothing
       - **Dove vs Dove**: a coin flip decides — winner gains $V$, loser gets nothing
    4. The next generation is sampled proportional to fitness: individuals with higher fitness are more likely to be represented
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    pop_size = mo.ui.slider(50, 5000, value=200, step=50, label="Population size")
    n_generations = mo.ui.slider(20, 200, value=100, step=10, label="Generations")
    initial_hawk_freq = mo.ui.slider(
        0.0, 1.0, value=0.5, step=0.05, label="Initial hawk frequency"
    )
    n_runs = mo.ui.slider(1, 20, value=5, step=1, label="Number of runs")
    run_button = mo.ui.run_button(label="Run simulation")
    mo.hstack(
        [
            mo.vstack([pop_size, n_generations]),
            mo.vstack([initial_hawk_freq, n_runs]),
            run_button,
        ]
    )
    return initial_hawk_freq, n_generations, n_runs, pop_size, run_button


@app.cell
def _(
    C,
    V,
    initial_hawk_freq,
    mo,
    n_generations,
    n_runs,
    np,
    plt,
    pop_size,
    run_button,
):
    mo.stop(not run_button.value)


    def simulate_hawk_dove(N, n_gen, p0, V_val, C_val, rng):
        """Simulate hawk-dove dynamics in a finite population."""
        n_hawks = int(N * p0)
        hawk_freqs_a = np.zeros(n_gen + 1)
        hawk_freqs_a[0] = n_hawks / N
        baseline = C_val + 1

        for gen in range(n_gen):
            strategies_a = np.array([1] * n_hawks + [0] * (N - n_hawks))
            rng.shuffle(strategies_a)

            fitness_a = np.full(N, baseline, dtype=float)
            indices_a = rng.permutation(N)
            for i in range(0, N - 1, 2):
                a, b = indices_a[i], indices_a[i + 1]
                sa, sb = strategies_a[a], strategies_a[b]
                if sa == 1 and sb == 1:
                    if rng.random() < 0.5:
                        fitness_a[a] += V_val
                        fitness_a[b] -= C_val
                    else:
                        fitness_a[a] -= C_val
                        fitness_a[b] += V_val
                elif sa == 1 and sb == 0:
                    fitness_a[a] += V_val
                elif sa == 0 and sb == 1:
                    fitness_a[b] += V_val
                else:
                    if rng.random() < 0.5:
                        fitness_a[a] += V_val
                    else:
                        fitness_a[b] += V_val

            fitness_a = np.maximum(fitness_a, 0)
            hawk_fitness_total = fitness_a[strategies_a == 1].sum()
            total_fitness = fitness_a.sum()
            if total_fitness > 0:
                n_hawks = rng.binomial(N, hawk_fitness_total / total_fitness)
            else:
                n_hawks = rng.binomial(N, 0.5)

            hawk_freqs_a[gen + 1] = n_hawks / N

        return hawk_freqs_a


    _rng = np.random.default_rng()
    _all_runs_l = [
        simulate_hawk_dove(
            pop_size.value,
            n_generations.value,
            initial_hawk_freq.value,
            V,
            C,
            _rng,
        )
        for _ in range(n_runs.value)
    ]

    fig2, ax2 = plt.subplots(figsize=(8, 5))
    for _run in _all_runs_l:
        ax2.plot(_run, alpha=0.4, linewidth=1.2, color="steelblue")

    _mean_freqs_a = np.mean(_all_runs_l, axis=0)
    ax2.plot(
        _mean_freqs_a, color="firebrick", linewidth=2.5, label="Mean trajectory"
    )

    if V < C:
        _p_star = V / C
        ax2.axhline(
            _p_star,
            color="gray",
            linestyle="--",
            alpha=0.7,
            label=f"ESS p* = V/C = {_p_star:.2f}",
        )

    ax2.set_xlabel("Generation", fontsize=12)
    ax2.set_ylabel("Hawk Frequency", fontsize=12)
    ax2.set_title(
        f"Hawk-Dove Simulation (N={pop_size.value}, V={V}, C={C})", fontsize=14
    )
    ax2.set_ylim(-0.02, 1.02)
    ax2.legend(fontsize=11)
    fig2.tight_layout()
    fig2
    return


if __name__ == "__main__":
    app.run()
