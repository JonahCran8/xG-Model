import pandas as pd

def create_table(df: pd.DataFrame) -> pd.DataFrame:
    df = df[df["shot.type.name"] == "Open Play"]
    return pd.DataFrame({
        "x": df.location.str[0],
        "y": df.location.str[1],
        "goal": df["shot.outcome.name"] == "Goal",
    })