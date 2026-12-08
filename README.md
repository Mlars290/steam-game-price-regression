# 🎮 Steam Games Price Regression

**STAT 311 · Regression Analysis · Metro State**

*What makes a Steam game cost what it costs?*

---

## 👥 Team

**Maria Larson** (primary analyst and author)
- Chose the dataset and wrote the Python script that cleaned and sampled it
- Created the GitHub repository, data dictionary, and README
- Built the qualitative-predictor dataset (Mac, Linux, multiplayer, genres)
- Fit and compared all three regression models in JMP
- Fixed the multicollinearity (total reviews and proportion positive, VIF check)
- Ran the diagnostics: residual plots, Cook's D with sensitivity refit, R² PRESS, higher-order terms
- Wrote the final report and built the presentation

**Patrick Kohout**
- Checked the sample in JMP
- Exploratory plots and summary statistics (Checkpoint 3)
- Part of the assumptions analysis (Checkpoint 3)
- Modeling questions (log model, curvature and interactions, qualitative predictors)

See the Contribution Statement on page 1 of the final report for details.

## 📊 Data

**Steam Games Dataset**, 124,146 games
🔗 [View on Hugging Face](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)

The analysis uses a random sample of 3,500 paid games with a Metacritic score, in [`data/steam_sample_qual.csv`](data/steam_sample_qual.csv). The final model uses 3,425 of these games (games with zero reviews are dropped).

The earlier sample is in [`data/steam_sample.csv`](data/steam_sample.csv).

Variable descriptions are in the [data dictionary](data/DATA_DICTIONARY.md).

To use the data, open the CSV in JMP (File > Open).

## 📈 Final Model

Response: Log(price). 18 predictors (R² = 0.198, adjusted R² = 0.194, n = 3,425).

Full details are in the report.

## 📁 Project Structure

| Folder | Contents |
|--------|----------|
| `data/` | Sample data and data dictionary |
| `code/` | Python script used to clean and sample the data |
| `jmp/` | JMP file with the models and diagnostics |
| `report/` | Final report (PDF) |

## 🛠️ Tools

| Tool | Link |
|------|------|
| JMP | [jmp.com](https://www.jmp.com) |
| Dataset | [Hugging Face](https://huggingface.co/datasets/FronkonGames/steam-games-dataset) |
| Python | Used to clean and sample the data |
