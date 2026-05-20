import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "outputs"


def energy_vs_popularity(df, sample_size: int = 5000):
    corr = df["energy"].corr(df["popularity"])

    sample = df.sample(min(sample_size, len(df)), random_state=42)

    plt.figure(figsize=(9, 6))
    plt.scatter(sample["energy"], sample["popularity"],
                alpha=0.25, s=10, color="#1DB954")
    plt.xlabel("Energy")
    plt.ylabel("Popularity")
    plt.title(f"Energy vs Popularity (Pearson r = {corr:.3f})")
    plt.tight_layout()
    plt.savefig(OUT / "energy_vs_popularity.png", dpi=120)
    plt.close()

    return corr