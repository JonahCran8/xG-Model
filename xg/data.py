from pathlib import Path
import warnings
import pandas as pd
from statsbombpy import sb
from statsbombpy.api_client import NoAuthWarning

warnings.simplefilter("ignore", NoAuthWarning)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def get_ids(competition: str, season: str) -> tuple[int, int]:
    comps = sb.competitions()
    row = comps[(comps.competition_name == competition) &
                (comps.season_name == season)]
    if row.empty:
        raise ValueError(f"No data for {competition} {season}")
    return int(row.competition_id.iloc[0]), int(row.season_id.iloc[0])


def download_shots(competition_id: int, season_id: int) -> pd.DataFrame:
    matches = sb.matches(competition_id=competition_id, season_id=season_id)
    shots = []
    for match_id in matches.match_id:
        ev = sb.events(match_id=match_id)
        shots.append(ev[ev.type == "Shot"])
    return pd.concat(shots, ignore_index=True)