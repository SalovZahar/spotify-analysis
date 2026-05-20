import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "outputs"
OUT.mkdir(exist_ok=True)


def top_genres_by_popularity(df, top_n: int = 15):
    genre_stats = (
        df.groupby("track_genre")["popularity"]
        .agg(["mean", "count"])
        .sort_values("mean", ascending=False)
        .head(top_n)
    )

    plt.figure(figsize=(10, 6))
    plt.barh(genre_stats.index[::-1], genre_stats["mean"][::-1], color="#1DB954")
    plt.xlabel("Средняя популярность")
    plt.title(f"Top-{top_n} жанров по средней популярности")
    plt.tight_layout()
    plt.savefig(OUT / "top_genres.png", dpi=120)
    plt.close()

    return genre_stats