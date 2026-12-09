<h1 align="center">🎮 Steam Games Price Regression</h1>

<p align="center">
  <b>STAT 311 · Regression Analysis · Metro State</b><br>
  <i>What makes a Steam game cost what it costs?</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Course-STAT%20311-blue" alt="Course">
  <img src="https://img.shields.io/badge/Software-JMP-orange" alt="JMP">
  <img src="https://img.shields.io/badge/Data-124%2C146%20games-brightgreen" alt="Data">
  <img src="https://img.shields.io/badge/Status-Final%20submission-brightgreen" alt="Status">
</p>

---

## 👥 Team
**Maria Larson** (primary analyst and author)
- Chose the dataset and wrote the Python script that cleaned and sampled it
- Created the GitHub repository, data dictionary, and README
- Built the qualitative-predictor dataset (Mac, Linux, multiplayer, genres)
- Fit and compared all three regression models in JMP
- Fixed the multicollinearity (total reviews and proportion positive, VIF check)
- Ran the diagnostics: residual plots, Cook's D with a sensitivity refit, and R² PRESS
- Wrote the final report and built the presentation

**Patrick Kohout**
- Opened and checked the sample in JMP
- Exploratory plots and summary statistics (Checkpoint 3)
- Part of the residual and assumption analysis (Checkpoint 3)
- Raised modeling questions (log model, curvature and interaction terms, qualitative predictors)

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

## 🖼️ Key Results (JMP output)

**Price is right-skewed; log price is close to symmetric**

![Distributions of price and log price](images/01_price_and_log_price_distributions.png)

**Final model: Summary of Fit and parameter estimates** (R² = 0.198, adjusted R² = 0.194, n = 3,425)

![Model 3 summary of fit](images/03_model3_summary_of_fit.png)
![Model 3 parameter estimates](images/04_model3_parameter_estimates.png)

**Which predictors matter** (Effect Summary)

![Effect summary](images/05_model3_effect_summary.png)

**Diagnostics**

![Residual by predicted](images/06_residual_by_predicted.png)
![Residual normal quantile plot](images/07_residual_normal_quantile_plot.png)
![Cook's distance](images/09_cooks_distance.png)
![PRESS statistics](images/11_press_statistics.png)

All figures were produced in JMP. The full set is in the [`images/`](images) folder and in the report.

## 📁 Project Structure
| Location | Contents |
|--------|----------|
| `data/` | Sample data and data dictionary |
| `code/` | Python script used to clean and sample the data |
| `steam_sample_qual_project.jmp` | JMP file with the models and diagnostics |
| `report/` | Final report (PDF) |
| `slides/` | Final presentation |
| `images/` | JMP output figures used in the report |

## 🛠️ Tools
| Tool | Link |
|------|------|
| JMP | [jmp.com](https://www.jmp.com) |
| Dataset | [Hugging Face](https://huggingface.co/datasets/FronkonGames/steam-games-dataset) |
| Python | Used to clean and sample the data |

---

<p align="center"><sub>Made with ☕ and a lot of residual plots</sub></p>
