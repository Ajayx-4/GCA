# GAMEPULSE (2025–2026) - Gaming Companies and Selected Popular Games Analysis

**MCA | Introduction to Artificial Intelligence & Data Science using Python**

## Project aim
To explore three major gaming companies and a small sample of 45 notable games (15 associated with each company) using beginner-level Exploratory Data Analysis (EDA).

## What this project does
- Compares reported gaming revenue for Tencent, Sony and Microsoft/Xbox.
- Examines the release year, genre, platform and main monetization type of selected games.
- Calculates a simple exploratory correlation for the small group of Microsoft titles with a published 2025 Xbox list position.
- Uses a small number of source-backed 2025 Xbox list positions where available.
- Generates a bar chart, pie chart, histogram, scatter chart and line chart.
- Saves simple descriptive statistics and a text summary.

## Dataset size
- `data/games.csv`: 45 selected game records.
- `data/companies.csv`: 3 company records.
- Total: 48 data records across the two files.

The 45 games are a **curated sample of notable titles**, not a verified official top-15 ranking for every company. Game popularity is measured differently by different platforms and companies. See `SOURCES_AND_LIMITATIONS.md` before making claims about rankings.

## Software used
Python, Pandas, Matplotlib and Seaborn.

## Run in Windows / VS Code
1. Extract the ZIP file.
2. Open the `GAMEPULSE_MCA_FINAL` folder in VS Code.
3. Select **Terminal -> New Terminal**.
4. Run these commands one by one:

```bash
python --version
python -m venv .venv
```

On Windows PowerShell, activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install libraries and run the program:

```bash
python -m pip install -r requirements.txt
python main.py
```

If PowerShell does not allow activation, skip the activation command and run the installation and project commands with `python` as shown.

5. Open the `output` folder. The program creates seven chart images, `descriptive_statistics.csv` and `summary.txt`.

## Output charts
1. Company revenue bar chart
2. Main monetization pie chart
3. Release-year histogram
4. Release year vs 2025 Xbox list position scatter chart (only the selected Microsoft titles with a published rank)
5. Selected games by release year line chart
6. Genre bar chart
7. Selected games by company bar chart

## Team information
- Student 1: Add name and roll number
- Student 2 (optional): Add name and roll number

## Data sources
See `SOURCES_AND_LIMITATIONS.md` for source URLs, data notes and limitations.
