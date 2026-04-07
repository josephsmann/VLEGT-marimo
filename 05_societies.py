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
    # Lecture 5: The Evolution of Societies

    **VLEGT — Very Little Evolutionary Game Theory**
    *Richard McElreath*

    [YouTube Lecture](https://www.youtube.com/playlist?list=PLDcUM9US4XdPtHR9OZdjhYKVMv_RR42yk) |
    [Lecture Notes (PDF)](https://github.com/rmcelreath/VLEGT/blob/main/5_societies.pdf)

    ---

    ## Key Concepts
    - Group selection and multilevel selection
    - Cultural evolution and social norms
    - Punishment and institutional enforcement
    - The evolution of large-scale cooperation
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
    ## Multilevel Selection

    Cooperation can evolve when **between-group** selection is strong
    enough to overcome **within-group** selection favouring defectors.

    The Price equation decomposes evolutionary change into:

    $$\Delta \bar{p} = \underbrace{\text{Cov}(w_j, p_j)}_{\text{between-group}} + \underbrace{E[\text{Cov}(w_{ij}, p_{ij})]}_\text{within-group}$$
    """)
    return


@app.cell
def _(mo):
    n_groups_slider = mo.ui.slider(2, 20, value=8, step=1, label="Number of groups")
    migration_slider = mo.ui.slider(0, 0.5, value=0.05, step=0.01, label="Migration rate (m)")
    benefit_grp_slider = mo.ui.slider(1, 10, value=4, step=0.5, label="b (group benefit)")
    cost_grp_slider = mo.ui.slider(0.5, 8, value=1, step=0.5, label="c (individual cost)")
    mo.vstack([n_groups_slider, migration_slider, benefit_grp_slider, cost_grp_slider])
    return (
        benefit_grp_slider,
        cost_grp_slider,
        migration_slider,
        n_groups_slider,
    )


@app.cell
def _(
    benefit_grp_slider,
    cost_grp_slider,
    migration_slider,
    n_groups_slider,
    np,
    plt,
):
    _n = n_groups_slider.value
    _m = migration_slider.value
    _b = benefit_grp_slider.value
    _c = cost_grp_slider.value
    _generations = 50

    # Simple group selection simulation
    _rng = np.random.default_rng(42)
    _group_freqs = _rng.uniform(0, 1, _n)
    _history = [_group_freqs.copy()]

    for _gen in range(_generations):
        # Within-group: defectors gain advantage
        _fitness_coop = _group_freqs * _b - _c
        _fitness_defect = _group_freqs * _b
        _total_fitness = _group_freqs * _fitness_coop + (1 - _group_freqs) * _fitness_defect
        _total_fitness = np.maximum(_total_fitness, 0.01)
        _new_freqs = _group_freqs * _fitness_coop / _total_fitness
        _new_freqs = np.clip(_new_freqs, 0, 1)

        # Between-group: groups with more cooperators grow
        _group_fitness = _new_freqs * _b - _new_freqs * _c
        _group_fitness = _group_fitness - _group_fitness.min() + 0.1
        _weights = _group_fitness / _group_fitness.sum()

        # Differential reproduction of groups (replace worst with copy of best)
        if _rng.random() < 0.2:
            _worst = np.argmin(_new_freqs)
            _best = _rng.choice(_n, p=_weights)
            _new_freqs[_worst] = _new_freqs[_best]

        # Migration
        _mean_freq = _new_freqs.mean()
        _new_freqs = (1 - _m) * _new_freqs + _m * _mean_freq

        _group_freqs = _new_freqs
        _history.append(_group_freqs.copy())

    _history = np.array(_history)

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(12, 5))

    for _g in range(_n):
        _ax1.plot(_history[:, _g], alpha=0.5, linewidth=1)
    _ax1.plot(_history.mean(axis=1), color="black", linewidth=2.5, label="Population mean")
    _ax1.set_xlabel("Generation", fontsize=12)
    _ax1.set_ylabel("Frequency of cooperators", fontsize=12)
    _ax1.set_title("Group Trajectories", fontsize=14)
    _ax1.legend(fontsize=10)
    _ax1.set_ylim(0, 1)

    _ax2.hist(_history[-1], bins=15, color="steelblue", edgecolor="white", alpha=0.8)
    _ax2.set_xlabel("Final cooperator frequency", fontsize=12)
    _ax2.set_ylabel("Number of groups", fontsize=12)
    _ax2.set_title("Final Distribution", fontsize=14)
    _ax2.set_xlim(0, 1)

    _fig.suptitle(f"Multilevel Selection (n={_n}, m={_m}, b={_b}, c={_c})", fontsize=15)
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
