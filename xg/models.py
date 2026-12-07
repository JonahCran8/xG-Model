import pandas as pd


def get_cells(shots: pd.DataFrame):
    shots["cell_x"] = (shots.x // 2) * 2
    shots["cell_y"] = (shots.y // 2) * 2

def get_xg(shots: pd.DataFrame)-> pd.DataFrame:
    grid = shots.groupby(["cell_x", "cell_y"]).agg(
        shots=("goal", "size"),
        goals=("goal", "sum"),
    )
    grid["xg"] = grid.goals / grid.shots
    grid = grid.reset_index()
    grid = grid[grid.shots >= 10]
    grid = grid.sort_values("xg", ascending=False)
    print(grid)
    return grid

