import json
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
# Saved .pkl shot files
DATA_DIR = PROJECT_ROOT / "data"
# Cloned StatsBomb open-data repo
OPEN_DATA = PROJECT_ROOT / "open-data" / "data"


# Read a JSON file into Python lists/dicts
def read_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# Look up StatsBomb's competition_id and season_id from their names
def get_ids(competition: str, season: str) -> tuple[int, int]:
    comps = pd.DataFrame(read_json(OPEN_DATA / "competitions.json"))
    row = comps[(comps.competition_name == competition) &
                (comps.season_name == season)]
    if row.empty:
        raise ValueError(f"No data for {competition} {season}")
    return int(row.competition_id.iloc[0]), int(row.season_id.iloc[0])


# Read every match in a season and return all shot events as one table
def load_shots(competition_id: int, season_id: int) -> pd.DataFrame:
    matches = read_json(OPEN_DATA / "matches" / str(competition_id) / f"{season_id}.json")
    shots = []
    for m in matches:
        events = read_json(OPEN_DATA / "events" / f"{m['match_id']}.json")
        shots += [e for e in events if e["type"]["name"] == "Shot"]
    # Flatten nested JSON into columns
    return pd.json_normalize(shots)


# Combine .pkl shot files in data/ into one table
def load_all_shots() -> pd.DataFrame:
    frames = [pd.read_pickle(f) for f in DATA_DIR.glob("*.pkl")]
    return pd.concat(frames, ignore_index=True)