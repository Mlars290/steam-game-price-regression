<p align="center">
  <img src="assets/banner.svg" alt="What sets a Steam game's price? Real data, 3,425 games, 18 predictors, R-squared 0.198" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Data-Real%20Steam%20data-brightgreen" alt="Real data">
  <img src="https://img.shields.io/badge/Games-124%2C146-blue" alt="Games">
  <img src="https://img.shields.io/badge/Model-Multiple%20regression-purple" alt="Model">
  <img src="https://img.shields.io/badge/Software-JMP%20%2B%20Python-orange" alt="Software">
  <img src="https://img.shields.io/badge/Course-STAT%20311-lightgrey" alt="Course">
</p>

# 🎮 Steam Games Price Regression

**Author: Maria Larson** · STAT 311 Regression Analysis, Metro State · Final project

I analyzed **real, published Steam data** (not simulated) to answer one question: *which features of a game go with its price, and how much of the price do they explain?* I'm interested in game development, so I wanted to see what price actually goes with.

> 👇 **Click any section below to expand it.**

## ⚡ At a glance
| | |
|---|---|
| **Data** | Public Steam Games Dataset, 124,146 real games, used as published |
| **Sample** | 4,023 paid games with a Metacritic score → random 3,500 → **3,425** in the final model |
| **Model** | Multiple linear regression on log(price), **18 predictors**, built in JMP |
| **Fit** | R² = **0.198**, adjusted R² = 0.194, RMSE = 0.814 (log dollars), PRESS R² = 0.189 |
| **Takeaway** | Scale and quality go with higher prices, but about **80% of price is not explained** by these features |

<details>
<summary><b>📊 Real data: where it came from</b></summary>

<br>

- **Source:** the public [Steam Games Dataset (FronkonGames, Hugging Face)](https://huggingface.co/datasets/FronkonGames/steam-games-dataset). Real Steam games, not simulated or made up.
- **How I got to the sample:**
  `124,146 games → 4,023 paid games with a Metacritic score → random 3,500 (seed 311) → 3,425 after dropping 75 games with zero reviews`
- **Why paid games only:** free games earn money from in-game purchases, so their price means something different.
- **Prices in the sample:** median $4.74, mean $6.73, lowest $0.49, highest $69.99.
- Data and a data dictionary are in [`data/`](data). Open the CSV in JMP (File > Open).

</details>

<details>
<summary><b>🧪 Method: what I did and why</b></summary>

<br>

| What I did | Why |
|---|---|
| Used log(price) | Prices are lopsided; a few expensive games would dominate. The log fixes the skew. |
| Log(x + 1) for players, achievements, DLC, playtime | These counts are skewed too; the +1 handles zeros. |
| Replaced positive and negative reviews with **total reviews** and **share positive** | They were almost the same variable (r = 0.914, VIF near 10). After the fix the largest VIF is 4.2. |
| Coded Mac, Linux, multiplayer and 7 genres as **0/1** columns (in Python) | Regression needs numbers. 1 = the game has it. A game can have several genres. |
| Built three models | One change at a time: R² 0.092 → 0.185 → 0.198. |
| Ran diagnostics | Residual plots, quantile plot, Cook's D, and PRESS (leave-one-out cross-validation). |

R² and RMSE are only compared directly between models with the same response (Models 2 and 3).

</details>

<details>
<summary><b>📈 Findings: how big are the effects?</b></summary>

<br>

| Feature | Approximate effect on price |
|---|---|
| RPG genre | **+15.5%** |
| Metacritic score, +10 points | **+14.1%** |
| Peak players, doubled | **+10.8%** |
| Achievements, doubled | **+9.0%** |
| DLC, doubled | **+8.7%** |
| Mac support | **−9.9%** |
| Linux support | **−9.0%** |
| Total reviews, doubled | **−8.8%** |
| Strategy genre | **−7.7%** |

9 of 18 predictors are significant at 0.05. Not significant: share positive, playtime, required age, multiplayer, and five genres. These are **patterns, not causes**.

![Model 3 parameter estimates](images/04_model3_parameter_estimates.png)

</details>

<details>
<summary><b>🔎 Diagnostics: can the model be trusted?</b></summary>

<br>

- Residuals show no curve and no funnel; the quantile plot follows the line.
- Cook's D max = 0.0076, so no single game controls the result. Refit without the 18 most influential games: R² 0.213, same conclusions.
- PRESS R² = 0.189 vs 0.198, so overfitting looks limited.
- Assumptions were checked with plots, not formal tests.

![Residual by predicted](images/06_residual_by_predicted.png)
![Residual normal quantile plot](images/07_residual_normal_quantile_plot.png)
![Cook's distance](images/09_cooks_distance.png)

</details>

<details>
<summary><b>⚠️ Limitations</b></summary>

<br>

- **About 20% explained.** Reputation, marketing and release timing are not in the data.
- **Selection.** Only paid games with a Metacritic score, 4,023 of 124,146 games.
- **Observational.** The results show association, not cause.
- **No interactions or squared terms** were fit; residuals showed no curve.
- **No separate training/validation split.** Validation used PRESS (leave-one-out).
- **No formal tests** (for example Shapiro-Wilk); assumptions were checked visually.
- For comparison, a 2026 student study (Han, NHSJS) fit linear regression to 135,043 games including free ones and reported R² = 0.206 on held-out data, close to my 0.198.

</details>

<details>
<summary><b>🚀 How I would enhance it</b></summary>

<br>

1. **Use all 124,146 games**, including free ones, instead of a 3,500-game sample.
2. **Add stronger predictors:** release date, developer and publisher, full tag lists, store-page text.
3. **Test interactions** (for example genre × reviews) and squared terms.
4. **Add a proper training/validation split** with n large enough for it.
5. **Compare other models:** regularized regression and tree-based methods.
6. **Check how price changes over time** with a time-aware model.

</details>

<details>
<summary><b>💡 What I learned</b></summary>

<br>

- A weak model can still teach something: the honest finding is that most of what sets a price is not in the data.
- Check the model, don't trust one number: log transform, fix collinearity, use diagnostics and PRESS.
- Yes/no features become 0/1 predictors, and their coefficients read as percent differences.
- Explaining results clearly is its own skill, and the one I most want to keep building.

</details>

## 📁 Project structure
| Location | Contents |
|---|---|
| `data/` | Sample data and data dictionary |
| `code/` | Python script used to clean and sample the data |
| `steam_sample_qual_project.jmp` | JMP file with the models and diagnostics |
| `report/` | Final report (PDF) |
| `slides/` | Final presentation |
| `images/` | JMP output figures |
| `assets/` | README banner |

## 🛠️ Tools
JMP (models and diagnostics) · Python (cleaning, sampling, 0/1 columns) · [Hugging Face dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)

*Generative AI (Claude) was used with the instructor's permission to help draft and organize the report; the models and diagnostics were run in JMP.*
