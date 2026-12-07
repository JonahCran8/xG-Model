from xg.data import load_all_shots
from xg.features import create_table
from xg.models import *
from xg.plots import plot_grid
import pandas as pd

pd.set_option('display.max_rows', None)

CELL_SIZE = 2

df = load_all_shots()
shots = create_table(df)
goals = get_goals(shots, CELL_SIZE).sort_values(by="goals", ascending=False)
print(goals)
xg = get_xg(goals).sort_values(by="xg", ascending=False)
print(xg)
plot_grid(goals, CELL_SIZE, "goals")
plot_grid(goals, CELL_SIZE, "shots")
plot_grid(xg, CELL_SIZE, "xg")