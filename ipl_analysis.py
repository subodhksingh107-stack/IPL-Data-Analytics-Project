
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

print("✅ Data Loaded Successfully!")


print("\n===== FIRST 5 ROWS OF MATCHES =====")
print(matches.head())

print("\n===== BASIC INFO =====")
print(matches.info())

print("\n===== BASIC STATS =====")
print(matches.describe())



matches.dropna(subset=["winner"], inplace=True)


matches["player_of_match"] = matches["player_of_match"].fillna("Unknown")

print("\n✅ Data Cleaned!")
print("Remaining null values:")
print(matches.isnull().sum())


most_wins = matches["winner"].value_counts()
print("\n===== MOST WINS =====")
print(most_wins)

plt.figure(figsize=(12, 6))
sns.barplot(x=most_wins.values, y=most_wins.index, hue=most_wins.index, palette="viridis", legend=False)
plt.title("IPL - Most Matches Won by Each Team")
plt.xlabel("Number of Wins")
plt.ylabel("Team")
plt.tight_layout()
plt.savefig("most_wins.png")
plt.show()
print("✅ Bar chart saved as most_wins.png")



if "batter" in deliveries.columns:
    batter_col = "batter"
else:
    batter_col = "batsman"

top_scorers = deliveries.groupby(batter_col)["batsman_runs"].sum().sort_values(ascending=False).head(10)
print("\n===== TOP 10 RUN SCORERS =====")
print(top_scorers)


matches_per_season = matches["season"].value_counts().sort_index()
print("\n===== MATCHES PER SEASON =====")
print(matches_per_season)


plt.figure(figsize=(10, 5))
plt.plot(matches_per_season.index, matches_per_season.values, marker="o", color="blue")
plt.title("Number of Matches Per IPL Season")
plt.xlabel("Season")
plt.ylabel("Number of Matches")
plt.grid(True)
plt.tight_layout()
plt.savefig("matches_per_season.png")
plt.show()
print("✅ Line chart saved as matches_per_season.png")



runs_array = np.array(deliveries["total_runs"])

print("\n===== NUMPY STATS =====")
print("Average runs per ball :", np.mean(runs_array))
print("Max runs in one ball  :", np.max(runs_array))
print("Min runs in one ball  :", np.min(runs_array))
print("Total runs in all IPL :", np.sum(runs_array))

print("\n✅ IPL Analysis Complete!")