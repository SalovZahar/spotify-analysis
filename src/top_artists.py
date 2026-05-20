import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "outputs"


def top_artists(df, top_n: int = 10, min_tracks: int = 5):
    # У одного трека может быть несколько артистов через ';'
    exploded = df.assign(artist=df["artists"].str.split(";")).explode("artist")
    exploded["artist"] = exploded["artist"].str.strip()

    stats = (
        exploded.groupby("artist")["popularity"]
        .agg(["mean", "count"])
        .query("count >= @min_tracks")
        .sort_values("mean", ascending=False)
        .head(top_n)
    )

    plt.figure(figsize=(10, 6))
    plt.barh(stats.index[::-1], stats["mean"][::-1], color="#1DB954")
    plt.xlabel("Средняя популярность")
    plt.title(f"Top-{top_n} артистов (мин. {min_tracks} треков)")
    plt.tight_layout()
    plt.savefig(OUT / "top_artists.png", dpi=120)
    plt.close()

    return stats