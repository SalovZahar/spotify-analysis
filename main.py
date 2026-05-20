from src.load_data import load_data
from src.genres import top_genres_by_popularity
from src.energy_popularity import energy_vs_popularity
from src.top_artists import top_artists


def main():
    df = load_data()
    print(f"Загружено треков: {len(df):,}\n")

    print("ТОП ЖАНРОВ ПО СРЕДНЕЙ ПОПУЛЯРНОСТИ")
    print(top_genres_by_popularity(df), "\n")

    print("ENERGY vs POPULARITY")
    corr = energy_vs_popularity(df)
    print(f"Pearson correlation: {corr:.4f}\n")

    print("ТОП-10 АРТИСТОВ")
    print(top_artists(df))

    print("\nГрафики сохранены в папку outputs/")


if __name__ == "__main__":
    main()