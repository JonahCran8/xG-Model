from pathlib import Path
import json
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OPEN_DATA = Path(__file__).resolve().parent.parent / "open-data" / "data"

def read_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def get_ids(competition: str, season: str) -> tuple[int, int]:
    comps = pd.DataFrame(read_json(OPEN_DATA / "competitions.json"))
    row = comps[(comps.competition_name == competition) &
                (comps.season_name == season)]
    if row.empty:
        raise ValueError(f"No data for {competition} {season}")
    return int(row.competition_id.iloc[0]), int(row.season_id.iloc[0])


def load_shots(competition_id: int, season_id: int) -> pd.DataFrame:
    matches = read_json(OPEN_DATA / "matches" / str(competition_id) / f"{season_id}.json")
    shots = []
    for m in matches:
        events = read_json(OPEN_DATA / "events" / f"{m['match_id']}.json")
        shots += [e for e in events if e["type"]["name"] == "Shot"]
    return pd.json_normalize(shots)

def load_all_shots() -> pd.DataFrame:
    frames = []
    for file in DATA_DIR.glob("*.pkl"):
        frames.append(pd.read_pickle(file))
    return pd.concat(frames, ignore_index=True)