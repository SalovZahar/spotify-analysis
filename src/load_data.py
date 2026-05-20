import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "dataset.csv"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.drop(columns=[c for c in ["Unnamed: 0"] if c in df.columns])
    df = df.dropna(subset=["artists", "track_genre", "popularity", "energy"])
    df = df.drop_duplicates(subset=["track_id"])
    return df