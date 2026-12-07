from xg.data import load_all_shots
from xg.features import create_table
from xg.models import get_cells, get_xg
import pandas as pd

pd.set_option("display.max_rows", None)

df = load_all_shots()
shots = create_table(df)
get_cells(shots)


xg = get_xg(shots)


