from xg.data import load_all_shots
from xg.features import create_table

df = load_all_shots()
shots = create_table(df)
print(shots)

