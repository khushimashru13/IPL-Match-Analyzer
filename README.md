# IPL Match Analyzer

## Project description
IPL Match Analyzer is a menu-driven Python application that studies historical IPL match data. It investigates whether the team winning the toss also wins the match and reports team, venue, player and season statistics.

## Objectives
- Load, inspect and clean the IPL matches dataset.
- Analyse data using Pandas and NumPy-compatible Python data processing.
- Visualise findings using Matplotlib.
- Use functions, a class and user-defined modules.
- Save an analysis report to a text or CSV file.

## Dataset
Download `matches.csv` from the **IPL Complete Dataset** on Kaggle and place it in the same folder as `main.py`. The optional `deliveries.csv` file is not required by this version.

The program displays the actual column names and seasons in your downloaded file through **Dataset overview**. Record those values here after running the program. Dataset versions can cover different seasons and may use different column names.

## Features
1. Dataset overview: rows, columns, first five rows, data types, missing values and seasons.
2. Team performance: matches played, matches won and win percentage.
3. Toss analysis: how often the toss winner also won the match.
4. Venue analysis: wins batting first versus fielding first.
5. Top 10 Player of the Match award winners.
6. Head-to-head comparison between two teams.
7. Three Matplotlib charts.
8. Save report as TXT or CSV.

Matches with no winner are excluded from win percentages and toss outcome calculations.

## Chart explanations

### 1. Wins by Each Team — Bar Chart
This chart compares the total number of matches won by each IPL team. The x-axis shows team names and the y-axis shows matches won. Taller bars indicate teams with more wins in the downloaded dataset.

### 2. Toss Winner Match Result — Pie Chart
This chart compares matches in which the toss-winning team also won the match with matches in which it lost. The percentages help assess whether winning the toss is associated with winning the match. It shows association, not proof that the toss caused the result.

### 3. Matches Played Per Season — Line Chart
This chart displays the number of matches recorded in each IPL season. The x-axis represents seasons and the y-axis represents matches played. It helps show how the number of matches changed over time.

## Project files
- `main.py`: menu and user interaction.
- `ipl_analyzer.py`: IPLAnalyzer class and report generation.
- `analysis.py`: cleaning and analysis functions.
- `charts.py`: Matplotlib chart creation.
- `matches.csv`: dataset file to be downloaded separately.
- `requirements.txt`: required Python packages.

## How to run
1. Install Python.
2. Download `matches.csv` from Kaggle and place it beside `main.py`.
3. Open a terminal in this project folder.
4. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Run:

   ```bash
   python main.py
   ```

## Conclusion
The program uses historical IPL match results to calculate whether the toss winner also won the match. The final conclusion should be written after running the analysis on the selected dataset and referring to the calculated percentage and charts. Results may differ depending on the dataset version and seasons included.
