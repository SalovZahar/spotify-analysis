# Spotify Tracks Analysis

Анализ публичного датасета [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset) (114 000 треков, 125 жанров).

## Вопросы исследования
1. Какие жанры самые популярные (по средней `popularity`)?
2. Зависит ли энергичность трека (`energy`) от популярности?
3. Топ-10 артистов по средней популярности треков.

> В датасете нет колонки `streams`, поэтому в качестве прокси используется метрика `popularity` (0–100) от Spotify API.

## Стек
- Python 3.10+
- pandas, matplotlib, numpy

## Установка
```bash
git clone <repo-url>
cd spotify-analysis
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Данные
1. Скачать `dataset.csv` с Kaggle.
2. Положить в `data/dataset.csv`.

## Запуск
```bash
python main.py
```

Результаты:
- Таблицы — в консоли
- Графики — в `outputs/`:
  - `top_genres.png`
  - `energy_vs_popularity.png`
  - `top_artists.png`

## Структура
```
src/
├── load_data.py          # загрузка и очистка
├── genres.py             # анализ жанров
├── energy_popularity.py  # корреляция energy↔popularity
└── top_artists.py        # топ артистов
```

## Выводы
```
ТОП ЖАНРОВ ПО СРЕДНЕЙ ПОПУЛЯРНОСТИ
mean  count
track_genre                        
k-pop              59.423581    916
pop-film           59.096933    815
metal              56.422414    232
chill              53.738683    972
latino             51.788945    398
sad                51.109929    564
Olivia Rodrigo  87.400000      5
One Direction   83.000000      5
Olivia Rodrigo  87.400000      5
One Direction   83.000000      5
Lil Nas X       82.750000      8
```

![img_1.png](img_1.png)

![img_2.png](img_2.png)

![img_3.png](img_3.png)