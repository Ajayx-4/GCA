"""GAMEPULSE - beginner-level gaming companies EDA project."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Find the project folders and read the two small CSV files.
BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)

games = pd.read_csv(DATA / "games.csv")
companies = pd.read_csv(DATA / "companies.csv")

# Simple data cleaning: remove duplicate games and fix numeric columns.
games = games.drop_duplicates(subset="Game").dropna(subset=["Game", "Company"])
games["Release_Year"] = pd.to_numeric(games["Release_Year"], errors="coerce")
games["Chart_Position"] = pd.to_numeric(games["Chart_Position"], errors="coerce")

sns.set_theme(style="whitegrid")

# Print a few basic facts for the project demonstration.
print("\nGAMEPULSE - Gaming Companies and Popular Games")
print("Number of selected games:", len(games))
print("Number of companies:", games["Company"].nunique())
print("\nSelected games by company:")
print(games.groupby("Company")["Game"].count())
print("\nMost common genres:")
print(games["Genre"].str.split("; ").explode().value_counts().head(5))
print("\nCompany gaming revenue (USD billions):")
print(companies[["Company", "Games_Revenue_USD_Billion"]].to_string(index=False))

# A simple correlation check for the Microsoft titles with published Xbox ranks.
rank_correlation = None
ranked_for_correlation = games[(games["Company"] == "Microsoft") & games["Chart_Position"].notna()]
if len(ranked_for_correlation) > 1:
    rank_correlation = ranked_for_correlation["Release_Year"].corr(ranked_for_correlation["Chart_Position"])
    print("\nCorrelation (release year and Xbox list position, ranked Microsoft sample):",
          round(rank_correlation, 2))

# 1. Bar chart: compare reported gaming revenue.
plt.figure(figsize=(7, 4))
plt.bar(companies["Company"], companies["Games_Revenue_USD_Billion"])
plt.title("Gaming Revenue of Three Selected Companies")
plt.ylabel("USD billions (reported fiscal periods)")
plt.tight_layout()
plt.savefig(OUTPUT / "01_company_revenue_bar.png", dpi=150)
plt.close()

# 2. Pie chart: show the main monetization type of selected games.
main_type = games["Monetization"].str.split(";").str[0].str.strip()
type_counts = main_type.value_counts()
plt.figure(figsize=(6, 6))
plt.pie(type_counts, labels=type_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Main Monetization Type in the Selected Games")
plt.tight_layout()
plt.savefig(OUTPUT / "02_monetization_pie.png", dpi=150)
plt.close()

# 3. Histogram: show how the selected games are spread by release year.
plt.figure(figsize=(8, 4))
plt.hist(games["Release_Year"].dropna(), bins=10, edgecolor="black")
plt.title("Release-Year Distribution of Selected Games")
plt.xlabel("Release year")
plt.ylabel("Number of games")
plt.tight_layout()
plt.savefig(OUTPUT / "03_release_year_histogram.png", dpi=150)
plt.close()

# 4. Scatter chart: use only Microsoft games with a published 2025 Xbox rank.
ranked = games[(games["Company"] == "Microsoft") & games["Chart_Position"].notna()]
plt.figure(figsize=(8, 4.5))
plt.scatter(ranked["Release_Year"], ranked["Chart_Position"], s=75)
for _, row in ranked.iterrows():
    offset = (6, 8)
    if row["Game"] == "DOOM: The Dark Ages":
        offset = (6, -12)
    plt.annotate(row["Game"], (row["Release_Year"], row["Chart_Position"]),
                 xytext=offset, textcoords="offset points", fontsize=7)
plt.gca().invert_yaxis()  # Rank 1 appears near the top because it is the highest rank.
plt.title("Release Year vs 2025 Xbox List Position (Selected Microsoft Games)")
plt.xlabel("Release year")
plt.ylabel("2025 Xbox list position (lower number = higher position)")
plt.tight_layout()
plt.savefig(OUTPUT / "04_release_year_vs_xbox_rank_scatter.png", dpi=150)
plt.close()

# 5. Line chart: count selected games released in each year.
year_counts = games["Release_Year"].value_counts().sort_index()
plt.figure(figsize=(8, 4))
plt.plot(year_counts.index, year_counts.values, marker="o")
plt.title("Number of Selected Games Released by Year")
plt.xlabel("Release year")
plt.ylabel("Number of games in this sample")
plt.tight_layout()
plt.savefig(OUTPUT / "05_games_by_year_line.png", dpi=150)
plt.close()

# 6. Bar chart: show the most common genres in the sample.
genres = games["Genre"].str.split("; ").explode().value_counts().head(8)
plt.figure(figsize=(8, 4.5))
plt.barh(genres.index[::-1], genres.values[::-1])
plt.title("Most Common Genres in the Selected Games")
plt.xlabel("Number of game titles")
plt.tight_layout()
plt.savefig(OUTPUT / "06_genres_bar.png", dpi=150)
plt.close()

# 7. Bar chart: count selected titles for each company.
company_counts = games["Company"].value_counts()
plt.figure(figsize=(7, 4))
plt.bar(company_counts.index, company_counts.values)
plt.title("Number of Selected Games per Company")
plt.ylabel("Number of games")
plt.tight_layout()
plt.savefig(OUTPUT / "07_games_by_company_bar.png", dpi=150)
plt.close()

# Save simple descriptive statistics and a small summary text file.
games[["Release_Year", "Chart_Position"]].describe().to_csv(OUTPUT / "descriptive_statistics.csv")
summary = [
    "GAMEPULSE - PROJECT SUMMARY",
    f"Game records analysed: {len(games)}",
    f"Companies included: {games['Company'].nunique()}",
    f"Most common genre: {games['Genre'].str.split('; ').explode().value_counts().idxmax()}",
    f"Most common main monetization type: {main_type.value_counts().idxmax()}",
    f"Games with a numeric 2025 Xbox list position: {len(ranked)}",
    f"Exploratory release-year/rank correlation: {rank_correlation:.2f}" if rank_correlation is not None else "Correlation: not available",
    "Note: this is a selected educational sample, not an official global top-15 ranking.",
    "The line chart counts selected sample titles by release year; it is not a market-sales trend."
]
(OUTPUT / "summary.txt").write_text("\n".join(summary), encoding="utf-8")
print("\nFinished! Seven charts, descriptive statistics and summary.txt are in the output folder.")
