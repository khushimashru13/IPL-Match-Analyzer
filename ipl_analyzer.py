import os
import pandas as pd
from analysis import (
    clean_matches, team_summary, toss_summary, venue_summary,
    player_awards, head_to_head_summary
)
from charts import create_charts

class IPLAnalyzer:
    def __init__(self, filename):
        self.filename = filename
        self.raw_data = None
        self.data = None

    def load_data(self):
        self.raw_data = pd.read_csv(self.filename)
        self.data = clean_matches(self.raw_data)
        print(f"Dataset loaded successfully: {len(self.data)} matches.")

    def dataset_overview(self):
        print("\n--- DATASET OVERVIEW ---")
        print("Rows and columns:", self.data.shape)
        print("\nFirst 5 rows:")
        print(self.data.head().to_string(index=False))
        print("\nColumn names:")
        print(list(self.data.columns))
        print("\nData types:")
        print(self.data.dtypes.to_string())
        print("\nMissing values:")
        print(self.data.isnull().sum().to_string())
        seasons = sorted(self.data["season"].dropna().unique().tolist())
        print("\nSeasons covered:", ", ".join(map(str, seasons)))

    def team_performance(self):
        print("\n--- TEAM PERFORMANCE ---")
        print(team_summary(self.data).to_string(index=False))

    def toss_analysis(self):
        result = toss_summary(self.data)
        print("\n--- TOSS ANALYSIS ---")
        print("Matches with a winner :", result["matches"])
        print("Toss winner won the match :", result["won"])
        print("Toss winner lost the match :", result["lost"])
        print(f"Toss winner win percentage : {result['percentage']:.2f}%")

    def venue_analysis(self, venue):
        if not venue:
            print("Please enter a venue name.")
            return
        result = venue_summary(self.data, venue)
        if result is None:
            available = sorted(self.data["venue"].dropna().unique())
            print("Venue not found. Some available venues:")
            print(", ".join(available[:15]))
            return
        print("\n--- VENUE ANALYSIS ---")
        print("Matches with a winner :", result["matches"])
        print(f"Won batting first : {result['batting_first']} ({result['batting_pct']:.2f}%)")
        print(f"Won fielding first : {result['fielding_first']} ({result['fielding_pct']:.2f}%)")
        print(result["note"])

    def top_player_awards(self):
        print("\n--- TOP 10 PLAYER OF THE MATCH WINNERS ---")
        awards = player_awards(self.data)
        if awards.empty:
            print("Player of the Match column is not available.")
        else:
            print(awards.to_string())

    def head_to_head(self, team1, team2):
        first, second, played, first_wins, second_wins, no_result = head_to_head_summary(
            self.data, team1, team2
        )
        print("\n--- HEAD-TO-HEAD RECORD ---")
        print("Matches played :", played)
        print(f"{first} won :", first_wins)
        print(f"{second} won :", second_wins)
        print("No result :", no_result)

    def show_charts(self):
        create_charts(self.data)

    def save_report(self, filename):
        if not filename.lower().endswith((".txt", ".csv")):
            filename += ".txt"
        if filename.lower().endswith(".csv"):
            team_summary(self.data).to_csv(filename, index=False)
        else:
            toss = toss_summary(self.data)
            with open(filename, "w", encoding="utf-8") as report:
                report.write("IPL MATCH ANALYZER REPORT\n")
                report.write("========================\n\n")
                report.write(f"Dataset rows and columns: {self.data.shape}\n")
                report.write("Seasons: " + ", ".join(map(str, sorted(self.data["season"].dropna().unique()))) + "\n\n")
                report.write("TEAM PERFORMANCE\n")
                report.write(team_summary(self.data).to_string(index=False) + "\n\n")
                report.write("TOSS ANALYSIS\n")
                report.write(f"Matches with a winner: {toss['matches']}\n")
                report.write(f"Toss winner won: {toss['won']}\n")
                report.write(f"Toss winner lost: {toss['lost']}\n")
                report.write(f"Toss winner win percentage: {toss['percentage']:.2f}%\n\n")
                report.write("TOP PLAYER OF THE MATCH WINNERS\n")
                report.write(player_awards(self.data).to_string() + "\n")
        print(f"Report saved to {filename}")
