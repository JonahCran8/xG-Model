from xg.data import download_shots, get_ids, DATA_DIR

DATASETS = {
    "Premier League": ["2015/2016"],
    "La Liga": ["2015/2016"]
}

DATA_DIR.mkdir(exist_ok=True)

for competition, seasons in DATASETS.items():
    for season in seasons:
        comp_id, season_id = get_ids(competition, season)
        #Store file name as the competition and season, replacing spaces with '_', and '/' with '-'
        filename = f"{competition}_{season}".replace(" ", "_").replace("/", "-") + ".pkl"
        df = download_shots(comp_id, season_id)
        #Store the path in the data folder
        path = DATA_DIR / filename
        df.to_pickle(path)

comp_id, season_id = get_ids("Premier League", "2015/2016")
df = download_shots(comp_id, season_id)

df.to_pickle(DATA_DIR / "shots.pkl")
print(len(df), "shots saved")