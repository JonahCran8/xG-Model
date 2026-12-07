from xg.data import load_shots, get_ids, DATA_DIR

DATASETS = {
    "Premier League": ["2015/2016", "2016/2017", "2018/2019", "2019/2020"],
    "La Liga": ["2015/2016", "2016/2017", "2018/2019", "2019/2020"],
}

for competition, seasons in DATASETS.items():
    for season in seasons:
        comp_id, season_id = get_ids(competition, season)
        filename = f"{competition}_{season}".replace(" ", "_").replace("/", "_") + ".pkl"
        path = DATA_DIR / filename
        df = load_shots(comp_id, season_id)
        df.to_pickle(path)
        print(len(df), "shots saved to", filename)