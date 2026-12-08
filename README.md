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

## 👤 Author
**Maria Larson**
(See the Contribution Statement in Appendix A of the final report.)

## 📊 Data
**Steam Games Dataset**, 124,146 games
🔗 [View on Hugging Face](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)

The analysis uses a random sample of 3,500 paid games with a Metacritic score, in [`data/steam_sample_qual.csv`](data/steam_sample_qual.csv). The final model uses 3,425 of these games (games with zero reviews are dropped).
The full sample before filtering is in [`data/steam_sample.csv`](data/steam_sample.csv).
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

---

<p align="center"><sub>Made with ☕ and a lot of residual plots</sub></p>
