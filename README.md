<p align="center">
  <img src="images/banner.svg" alt="What sets a Steam game's price? Real data, 3,425 games, 18 predictors, R-squared 0.198" width="100%">
</p>

<h1 align="center">Steam Games Price Regression</h1>

<p align="center">
  <b>What makes a Steam game cost what it costs?</b><br>
  A multiple regression analysis of real Steam data
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Data-Real%20Steam%20data-brightgreen" alt="Real data">
  <img src="https://img.shields.io/badge/Games-124%2C146-blue" alt="Games">
  <img src="https://img.shields.io/badge/Model-Multiple%20regression-purple" alt="Model">
  <img src="https://img.shields.io/badge/Software-JMP%20%7C%20Python-orange" alt="Software">
  <img src="https://img.shields.io/badge/Course-STAT%20311-lightgrey" alt="Course">
</p>

---

## Overview
**Author:** Maria Larson · STAT 311 Regression Analysis, Metro State · Final project

This project uses **real, published Steam data (not simulated)** to answer one question: *which features of a game go with its price, and how much of the price do they explain?* I am interested in game development, so I wanted to see what price actually goes with.

| | |
|---|---|
| **Data** | Public Steam Games Dataset, 124,146 real games, used as published |
| **Sample** | 4,023 paid games with a Metacritic score → random 3,500 → **3,425** in the final model |
| **Model** | Multiple linear regression on log(price), **18 predictors**, built in JMP |
| **Fit** | R² = **0.198**, adjusted R² = 0.194, RMSE = 0.814 (log dollars), PRESS R² = 0.189 |
| **Takeaway** | Scale and quality go with higher prices, but about **80% of price is not explained** by these features |

## My Work
- Chose the dataset and wrote the Python script that cleaned and sampled it
- Built the qualitative-predictor columns (Mac, Linux, multiplayer, genres) as 0/1 variables
- Fit and compared three regression models in JMP
- Fixed multicollinearity by replacing two review counts with total reviews and share positive (largest VIF from 9.7 to 4.2)
- Ran the diagnostics: residual plots, Cook's D with a sensitivity refit, and R² PRESS
- Wrote the final report and gave the final presentation

## Data
**Steam Games Dataset**, 124,146 real Steam games, used as published. [View on Hugging Face](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)

`124,146 games → 4,023 paid games with a Metacritic score → random 3,500 (seed 311) → 3,425 in the final model`

Games with zero reviews were dropped. Free games were left out because they earn money from in-game purchases, so their price means something different. In the sample the median price is $4.74, the mean is $6.73 and the highest is $69.99.

The analysis uses [`data/steam_sample_qual.csv`](data/steam_sample_qual.csv). Variable descriptions are in the [data dictionary](data/DATA_DICTIONARY.md). To use the data, open the CSV in JMP (File > Open).

## Methods
| Step | Why |
|---|---|
| Used log(price) as the response | Prices are right-skewed; the log removes the skew |
| Log(x + 1) for peak players, achievements, DLC and playtime | These counts are skewed; the +1 handles zeros |
| Replaced positive and negative review counts with total reviews and share positive | They were nearly the same variable (r = 0.914, VIF near 10) |
| Coded Mac, Linux, multiplayer and seven genres as 0/1 | Regression needs numeric inputs; a game can have several genres |
| Built three models | Model 1: price, 8 predictors. Model 2: log price, 8 predictors. Model 3: log price, 18 predictors |
| Checked diagnostics | Residual plots, quantile plot, Cook's D, PRESS (leave-one-out cross-validation) |

R² and RMSE are compared directly only between models with the same response (Models 2 and 3).

## Results
Final model: log(price) on 18 predictors (n = 3,425).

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

9 of 18 predictors are significant at 0.05. These are patterns, not causes.

**Price is right-skewed; log price is close to symmetric**

![Distributions of price and log price](images/01_price_and_log_price_distributions.png)

**Final model: Summary of Fit and parameter estimates**

![Model 3 summary of fit](images/03_model3_summary_of_fit.png)
![Model 3 parameter estimates](images/04_model3_parameter_estimates.png)

**Which predictors matter (Effect Summary)**

![Effect summary](images/05_model3_effect_summary.png)

## Diagnostics
Residuals show no curve and no funnel, and the quantile plot follows the line. Cook's D is at most 0.0076, so no single game controls the result. A refit without the 18 most influential games gives R² 0.213 and the same conclusions. PRESS R² is 0.189 against 0.198, so overfitting looks limited.

![Residual by predicted](images/06_residual_by_predicted.png)
![Residual normal quantile plot](images/07_residual_normal_quantile_plot.png)
![Cook's distance](images/09_cooks_distance.png)
![PRESS statistics](images/11_press_statistics.png)

All figures were produced in JMP. The full set is in [`images/`](images) and in the report.

## Limitations
- **About 20% explained.** Reputation, marketing and release timing are not in the data.
- **Selection.** Only paid games with a Metacritic score (4,023 of 124,146 games).
- **Observational.** Results show association, not cause.
- **No interactions or squared terms** were fit; residuals showed no curve.
- **No separate training/validation split.** Validation used PRESS (leave-one-out).
- **No formal tests** (such as Shapiro-Wilk); assumptions were checked with plots.
- For comparison, a 2026 student study (Han, NHSJS) fit linear regression to 135,043 games, including free ones, and reported R² = 0.206 on held-out data, close to this model's 0.198.

## Next Steps
1. Use all 124,146 games, including free ones, instead of a 3,500-game sample.
2. Add stronger predictors: release date, developer and publisher, full tag lists, store-page text.
3. Test interactions (for example genre × reviews) and squared terms.
4. Add a proper training/validation split.
5. Compare other models, such as regularized regression and tree-based methods.
6. Model how price changes over time.

## What I Learned
- A weak model can still teach something: most of what sets a price is not in the data.
- Check the model instead of trusting one number: log transform, fix collinearity, use diagnostics and PRESS. R² and RMSE compare directly only between models with the same response.
- Yes/no features become 0/1 predictors, and their coefficients read as percent differences.
- Explaining results clearly is its own skill, and the one I most want to keep building.

## Repository Structure
| Location | Contents |
|---|---|
| `data/` | Sample data and data dictionary |
| `code/` | Python script used to clean and sample the data |
| `steam_sample_qual_project.jmp` | JMP file with the models and diagnostics |
| `report/` | Final report (PDF) |
| `slides/` | Final presentation |
| `images/` | JMP output figures and the README banner |

## Tools
JMP (models and diagnostics) · Python (cleaning, sampling and 0/1 columns) · [Hugging Face dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)
