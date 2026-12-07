import pandas as pd

# Area to model: attacking half, in StatsBomb yards
X_MIN, X_MAX = 60, 120
Y_MIN, Y_MAX = 0, 80

def get_goals(shots: pd.DataFrame, cell_size: int) -> pd.DataFrame:
    shots = shots[shots["x"] >= X_MIN]
    goals = (pd.DataFrame({
              "cell_x": shots["x"] // cell_size * cell_size,
              "cell_y": shots["y"] // cell_size * cell_size,
              "goal": shots["goal"],
          })
          .groupby(["cell_x", "cell_y"])
          .agg(shots=("goal", "size"), goals=("goal", "sum"))
          .reset_index())
    return goals

def get_xg(goals: pd.DataFrame) -> pd.DataFrame:
    goals["xg"] = goals["goals"] / goals["shots"]
    goals = goals[goals["shots"] > 5]
    return goals