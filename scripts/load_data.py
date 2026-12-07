from xg.data import load_shots, get_ids, DATA_DIR

DATASETS = {
    "Premier League": ["2015/2016"],
    "La Liga": ["2015/2016"]
}

for competition in DATASETS:
    for season in DATASETS[competition]:
        comp_id, season_id = get_ids(competition, season)
        filename = f"{competition}_{season}".replace(" ", "_").replace("/", "_") + ".pkl"
        path = DATA_DIR / filename
        df = load_shots(comp_id, season_id)
        df.to_pickle(path)
        print(len(df), "shots saved to", filename)