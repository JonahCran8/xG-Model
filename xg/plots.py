import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from mplsoccer import Pitch

def plot_grid(grid: pd.DataFrame, cell: int = 1, stat: str = ""):
    table = grid.pivot(index="cell_y", columns="cell_x", values=stat).reindex(
        index=range(0, 80, cell), columns=range(60, 120, cell), fill_value=0).fillna(0)

    pitch = Pitch(pitch_type="statsbomb", half=True)
    fig, ax = pitch.draw(figsize=(8, 6))
    mesh = ax.pcolormesh(np.arange(60, 120 + cell, cell), np.arange(0, 80 + cell, cell),
                         table.values, cmap="RdYlGn_r", zorder=0,
                         antialiased=False, edgecolors="face", linewidth=0)
    fig.colorbar(mesh, ax=ax, label=stat)
    plt.show()