import os
import matplotlib.pyplot as plt
import pandas as pd
from analysis import team_summary, toss_summary

def create_charts(df, output_folder="charts"):
    os.makedirs(output_folder, exist_ok=True)

    # 1. Bar chart: wins by team
    summary = team_summary(df).sort_values("Won", ascending=False)
    plt.figure(figsize=(12, 6))
    plt.bar(summary["Team"], summary["Won"])
    plt.title("IPL Matches Won by Each Team")
    plt.xlabel("IPL Teams")
    plt.ylabel("Matches Won")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "team_wins.png"), dpi=150)
    plt.show()
    plt.close()

    # 2. Pie chart: toss winner won/lost
    toss = toss_summary(df)
    plt.figure(figsize=(7, 7))
    if toss["matches"]:
        plt.pie([toss["won"], toss["lost"]],
                labels=["Toss winner won match", "Toss winner lost match"],
                autopct="%1.1f%%", startangle=90)
    else:
        plt.text(0.5, 0.5, "No toss data available", ha="center", va="center")
    plt.title("Did the Toss Winner Win the Match?")
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "toss_analysis.png"), dpi=150)
    plt.show()
    plt.close()

    # 3. Line chart: matches per season
    season_counts = df["season"].dropna().value_counts()
    # Sort seasons chronologically where possible, otherwise alphabetically.
    season_counts = season_counts.reindex(sorted(season_counts.index, key=lambda x: (not str(x).isdigit(), int(x) if str(x).isdigit() else str(x))))
    plt.figure(figsize=(10, 5))
    plt.plot(season_counts.index.astype(str), season_counts.values, marker="o")
    plt.title("IPL Matches Played in Each Season")
    plt.xlabel("Season")
    plt.ylabel("Number of Matches")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "matches_per_season.png"), dpi=150)
    plt.show()
    plt.close()

    print(f"Charts saved in the '{output_folder}' folder.")
