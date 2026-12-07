from xg.data import load_shots, get_ids, DATA_DIR

DATASETS = {
    "Premier League": ["2015/2016"],
    "La Liga": ["2015/2016"],
    "Serie A": ["2015/2016"],
    "Ligue 1": ["2015/2016"],
    "FIFA World Cup": ["2018", "2022"],
    "UEFA Euro": ["2020", "2024"],
    "Copa America": ["2024"],
    "African Cup of Nations": ["2023"],
}

for competition, seasons in DATASETS.items():
    for season in seasons:
        comp_id, season_id = get_ids(competition, season)
        filename = f"{competition}_{season}".replace(" ", "_").replace("/", "_") + ".pkl"
        path = DATA_DIR / filename
        df = load_shots(comp_id, season_id)
        df.to_pickle(path)
        print(len(df), "shots saved to", filename)