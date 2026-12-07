import pandas as pd
def create_table(df: pd.DataFrame) -> pd.DataFrame:
    # Drop penalties, free kicks and corners
    df = df[df["shot.type.name"] == "Open Play"]
    return pd.DataFrame({
        # 0–120, attacking towards x = 120
        "x": df.location.str[0],
        # 0–80, goal centre at y = 40
        "y": df.location.str[1],
        "goal": df["shot.outcome.name"] == "Goal",
    })