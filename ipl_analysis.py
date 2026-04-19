# ==============================
# IPL DATA ANALYSIS PROJECT
# ==============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10,6)

# ==============================
# Load datasets
# ==============================
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

# ==============================
# Check column names (IMPORTANT)
# ==============================
print("Matches Columns:", matches.columns)
print("Deliveries Columns:", deliveries.columns)

# Detect correct column name automatically
batsman_col = 'batter' if 'batter' in deliveries.columns else 'batsman'

# ==============================
# Data Cleaning
# ==============================

matches['team1'] = matches['team1'].replace('Delhi Daredevils', 'Delhi Capitals')
matches['team2'] = matches['team2'].replace('Delhi Daredevils', 'Delhi Capitals')
matches['winner'] = matches['winner'].replace('Delhi Daredevils', 'Delhi Capitals')

# Drop only rows where winner is missing
matches = matches.dropna(subset=['winner'])

# ==============================
# 1. Most Successful Teams
# ==============================

wins = matches['winner'].value_counts().head(10)

sns.barplot(x=wins.index, y=wins.values)
plt.title("Top 10 Most Successful Teams")
plt.xticks(rotation=45)
plt.xlabel("Teams")
plt.ylabel("Wins")
plt.show()

# ==============================
# 2. Toss Impact
# ==============================

toss = pd.crosstab(matches['toss_winner'], matches['winner'])
print("\nToss Impact Table:\n")
print(toss)

# ==============================
# 3. Top 10 Batsmen
# ==============================

top_batsmen = deliveries.groupby(batsman_col)['batsman_runs'].sum() \
                        .sort_values(ascending=False).head(10)

sns.barplot(x=top_batsmen.values, y=top_batsmen.index)
plt.title("Top 10 Batsmen")
plt.xlabel("Runs")
plt.ylabel("Players")
plt.show()

# ==============================
# 4. Top 10 Bowlers
# ==============================

top_bowlers = deliveries.groupby('bowler')['is_wicket'].sum() \
                        .sort_values(ascending=False).head(10)

sns.barplot(x=top_bowlers.values, y=top_bowlers.index)
plt.title("Top 10 Bowlers")
plt.xlabel("Wickets")
plt.ylabel("Bowlers")
plt.show()

# ==============================
# 5. Most Sixes
# ==============================

sixes = deliveries[deliveries['batsman_runs'] == 6]
top_six = sixes[batsman_col].value_counts().head(10)

sns.barplot(x=top_six.values, y=top_six.index)
plt.title("Top Players with Most Sixes")
plt.xlabel("Sixes")
plt.ylabel("Players")
plt.show()

# ==============================
# 6. Matches per Stadium
# ==============================

stadiums = matches['venue'].value_counts().head(10)

sns.barplot(x=stadiums.values, y=stadiums.index)
plt.title("Top Stadiums by Matches")
plt.xlabel("Matches")
plt.ylabel("Stadiums")
plt.show()

print("\n✅ IPL Data Analysis Completed Successfully!")