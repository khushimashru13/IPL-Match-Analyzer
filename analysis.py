import pandas as pd

TEAM_RENAMES = {
    "Delhi Daredevils": "Delhi Capitals",
    "Deccan Chargers": "Sunrisers Hyderabad",  # Historical franchise naming note; kept consistent for basic team grouping.
    "Kings XI Punjab": "Punjab Kings",
    "Rising Pune Supergiant": "Rising Pune Supergiants",
}

def clean_matches(data):
    """Return a cleaned copy of the IPL matches dataframe."""
    df = data.copy()
    df.columns = [str(column).strip().lower().replace(" ", "_") for column in df.columns]

    required = ["team1", "team2", "winner", "toss_winner", "toss_decision", "venue", "season"]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError("Dataset is missing required columns: " + ", ".join(missing))

    for column in ["team1", "team2", "winner", "toss_winner"]:
        df[column] = df[column].astype("string").str.strip()
        df[column] = df[column].replace(TEAM_RENAMES)

    df["venue"] = df["venue"].astype("string").str.strip()
    df["season"] = df["season"].astype("string").str.strip()
    df["toss_decision"] = df["toss_decision"].astype("string").str.strip().str.lower()

    # Blank text values are treated as missing.
    for column in df.select_dtypes(include=["object", "string"]).columns:
        df[column] = df[column].replace(r"^\s*$", pd.NA, regex=True)

    return df

def team_summary(df):
    """Matches played, wins and win percentage; matches without a winner are excluded from wins."""
    teams = sorted(set(df["team1"].dropna()) | set(df["team2"].dropna()))
    rows = []
    for team in teams:
        played = int(((df["team1"] == team) | (df["team2"] == team)).sum())
        won = int((df["winner"] == team).sum())
        percentage = (won / played * 100) if played else 0
        rows.append({"Team": team, "Played": played, "Won": won, "Win %": round(percentage, 2)})
    return pd.DataFrame(rows).sort_values(["Won", "Team"], ascending=[False, True])

def toss_summary(df):
    valid = df[df["winner"].notna() & df["toss_winner"].notna()]
    won = int((valid["winner"] == valid["toss_winner"]).sum())
    lost = int(len(valid) - won)
    percentage = won / len(valid) * 100 if len(valid) else 0
    return {"matches": len(valid), "won": won, "lost": lost, "percentage": percentage}

def venue_summary(df, venue):
    matches = df[df["venue"].str.casefold() == venue.casefold()]
    matches = matches[matches["winner"].notna()]
    if matches.empty:
        return None
    batting_first = int((matches["result"].eq("runs")).sum()) if "result" in matches.columns else 0
    fielding_first = int((matches["result"].eq("wickets")).sum()) if "result" in matches.columns else 0
    return {
        "matches": len(matches),
        "batting_first": batting_first,
        "fielding_first": fielding_first,
        "batting_pct": batting_first / len(matches) * 100,
        "fielding_pct": fielding_first / len(matches) * 100,
        "note": "Based on the dataset's result column (runs = batting-first win; wickets = chasing/fielding-first win)."
    }

def player_awards(df, limit=10):
    if "player_of_match" not in df.columns:
        return pd.Series(dtype="int64")
    return df["player_of_match"].dropna().value_counts().head(limit)

def head_to_head_summary(df, team1, team2):
    team_names = set(df["team1"].dropna()) | set(df["team2"].dropna())
    lookup = {name.casefold(): name for name in team_names}
    if team1.casefold() not in lookup:
        raise ValueError(f"Team not found: {team1}")
    if team2.casefold() not in lookup:
        raise ValueError(f"Team not found: {team2}")
    first, second = lookup[team1.casefold()], lookup[team2.casefold()]
    if first == second:
        raise ValueError("Please enter two different team names.")
    matches = df[
        (((df["team1"] == first) & (df["team2"] == second)) |
         ((df["team1"] == second) & (df["team2"] == first)))
    ]
    first_wins = int((matches["winner"] == first).sum())
    second_wins = int((matches["winner"] == second).sum())
    no_result = int(matches["winner"].isna().sum())
    return first, second, len(matches), first_wins, second_wins, no_result
