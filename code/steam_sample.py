from datasets import load_dataset
import pandas as pd

ds = load_dataset("FronkonGames/steam-games-dataset")
df = ds["train"].to_pandas()

cols = ["required_age", "dlc_count", "achievements", "metacritic_score",
        "positive", "negative", "average_playtime_forever", "peak_ccu", "price"]

df = df[cols].apply(pd.to_numeric, errors="coerce").dropna()
print("Rows before filtering:", len(df))

# metacritic 0 means no score, price 0 means free game
df = df[(df["metacritic_score"] > 0) & (df["price"] > 0)]

print("Rows after cleaning:", len(df))
print(df.describe().round(2))
df.sample(min(3500, len(df)), random_state=311).to_csv("steam_sample.csv", index=False)
print("Saved steam_sample.csv")