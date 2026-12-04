# IPL Match Analyzer

## Project Description
IPL Match Analyzer is a menu-driven Python project that analyzes historical Indian Premier League (IPL) match data. It helps users understand team performance, toss results, venue statistics, player achievements and head-to-head records.

The project uses Python libraries such as Pandas, NumPy and Matplotlib to analyze data and create charts.

## Objectives
- Analyze the performance of IPL teams.
- Check whether winning the toss helps a team win the match.
- Compare batting-first and fielding-first results at different venues.
- Find the top 10 Players of the Match.
- Compare the performance of two selected teams.
- Display results using charts.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
  
## Dataset
The project uses the IPL `matches.csv` dataset downloaded from Kaggle.

The dataset contains match information such as:
- Season
- Teams
- Toss winner
- Toss decision
- Match winner
- Venue
- Player of the Match

Place `matches.csv` in the project folder before running the program.

## Project Features
1. **Dataset Overview:** Displays the number of rows, columns, data types and missing values.
2. **Team Performance:** Shows matches played, matches won and winning percentage for each team.
3. **Toss Analysis:** Calculates how often the toss-winning team also wins the match.
4. **Venue Analysis:** Compares results when teams bat first and field first at different venues.
5. **Top Players:** Displays the top 10 Players of the Match.
6. **Head-to-Head Analysis:** Compares the match records of two teams entered by the user.
7. **Charts:** Displays graphical representations of IPL data.
8. **Save Report:** Saves the analysis results into a file.

## Charts Explanation

### 1. Bar Chart – Wins by Team
This chart displays the total matches won by each IPL team. It helps compare team performance and identify the teams with the highest number of wins.

### 2. Pie Chart – Toss Winner Match Results
This chart shows how many times the toss-winning team also won the match compared with how many times it lost. It helps understand the relationship between winning the toss and winning the match.

### 3. Line Chart – Matches Played Each Season
This chart displays the number of IPL matches played in each season. It helps understand how the number of matches changed over the years.

## Project Structure
```text
IPL-Match-Analyzer/
│
├── main.py
├── analysis.py
├── charts.py
├── ipl_analyzer.py
├── matches.csv
├── README.md
└── requirements.txt
```

## Installation

Install the required libraries using:

```bash
pip install -r requirements.txt
```

## How to Run the Project

1. Download the IPL `matches.csv` dataset from Kaggle.
2. Keep the dataset in the project folder.
3. Open the project folder in VS Code.
4. Install the required Python libraries.
5. Run the following command:

```bash
python main.py
```

6. Select an option from the menu to perform the analysis.

## Menu Options

- 1 – Dataset Overview
- 2 – Team Performance
- 3 – Toss Analysis
- 4 – Venue Analysis
- 5 – Top Player of the Match Winners
- 6 – Head-to-Head Record
- 7 – Show Charts
- 8 – Save Report
- 0 – Exit

## Conclusion
IPL Match Analyzer makes IPL match data easier to understand through statistical analysis and graphical visualization. It helps users compare teams, study toss results, analyze venues and understand player performance.

## Author
**Khushi Mashru**
