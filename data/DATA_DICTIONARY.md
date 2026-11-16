# Data Dictionary (steam_sample.csv)

Created by Maria Larson · November 16, 2026
Note: Cleaned and sampled from the Steam Games Dataset for use in JMP.

| Variable | Meaning |
|----------|---------|
| price | Game price in USD (response variable) |
| required_age | Minimum age required to play |
| dlc_count | Number of DLC (add-on content) items |
| achievements | Number of achievements in the game |
| metacritic_score | Metacritic critic score (0-100) |
| positive | Number of positive user reviews |
| negative | Number of negative user reviews |
| average_playtime_forever | Average playtime per player, in minutes |
| peak_ccu | Peak number of concurrent users |

## Cleaning notes
- Source: 124,146 games
- Removed free games (price = 0) and games with no Metacritic score
- 4,023 games remained; 3,500 randomly sampled (seed = 311)
