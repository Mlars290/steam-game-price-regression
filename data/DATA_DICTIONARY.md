# Data Dictionary

Created by Maria Larson · November 16, 2026 · Updated December 8, 2026

Both files were cleaned and sampled from the Steam Games Dataset (124,146 games, FronkonGames, Hugging Face) for use in JMP.

## Files

| File | Rows | Use |
|------|------|-----|
| `steam_sample_qual.csv` | 3,500 | **Final analysis.** Includes the platform, multiplayer and genre variables. |
| `steam_sample.csv` | 3,500 | Earlier sample (numeric variables only), used in the first checkpoints. |

## Variables in `steam_sample_qual.csv`

| Variable | Meaning |
|----------|---------|
| price | Game price in USD (response variable; modeled as log price) |
| required_age | Minimum age required to play |
| dlc_count | Number of DLC (add-on content) items |
| achievements | Number of achievements in the game |
| metacritic_score | Metacritic critic score (0-100) |
| positive | Number of positive user reviews |
| negative | Number of negative user reviews |
| average_playtime_forever | Average playtime per player, in minutes |
| peak_ccu | Peak number of concurrent users (most players online at once) |
| windows, mac, linux | 1 if the game supports that platform, otherwise 0 |
| multiplayer | 1 if the game has multiplayer, otherwise 0 |
| genre_action, genre_adventure, genre_indie, genre_rpg, genre_simulation, genre_strategy, genre_casual | 1 if the game has that genre tag, otherwise 0 (a game can have several) |

## Variables created in JMP

Count variables are log-transformed as log(x + 1).

| Variable | Definition |
|----------|------------|
| Log price | log(price) |
| Log total | log(positive + negative + 1): how many people reviewed the game |
| Prop positive | positive / (positive + negative): share of reviews that are positive |
| Log dlc, Log achievements, Log playtime, Log ccu | log(x + 1) of dlc_count, achievements, average_playtime_forever, peak_ccu |

## Cleaning notes

- Source: 124,146 games.
- Removed free games (price = 0) and games with no Metacritic score.
- 4,023 games remained; 3,500 randomly sampled (seed = 311).
- The final model uses 3,425 of the 3,500: 75 games with zero reviews are dropped because Prop positive is undefined (0 divided by 0).
