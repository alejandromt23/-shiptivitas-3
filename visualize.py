import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("shiptivity.db")

with open("answer.sql", "r") as file:
    queries = file.read().split(";")

dau_query = queries[0]
card_query = queries[1]

dau_df = pd.read_sql_query(dau_query, conn)
card_df = pd.read_sql_query(card_query, conn)

print(dau_df)
print(card_df.head(10))

conn.close()

# Graph 1: Average Daily Active Users

plt.figure(figsize=(8, 6))

bars = plt.bar(
    dau_df["period"],
    dau_df["average_dau"],
    color=["#64748b", "#2563eb"],
    width=0.5
)

plt.bar_label(bars, fmt="%.2f", padding=5)

plt.title("Average Daily Active Users Before and After Release")
plt.xlabel("Feature Release Period")
plt.ylabel("Average Daily Active Users")
plt.ylim(0, 14)

plt.tight_layout()
plt.savefig("average_dau.png", dpi=300)
plt.close()

# Graph 2: Daily Status Changes by Card

card_df["change_date"] = pd.to_datetime(card_df["change_date"])

plt.figure(figsize=(12, 7))

scatter = plt.scatter(
    card_df["change_date"],
    card_df["cardID"],
    c=card_df["status_changes"],
    cmap="viridis",
    s=card_df["status_changes"] * 25,
    alpha=0.8,
    vmin=1,
    vmax=3
)

plt.colorbar(scatter, label="Number of Status Changes", ticks=[1, 2, 3])

plt.title("Daily Status Changes by Card")
plt.xlabel("Date")
plt.ylabel("Card ID")

plt.xticks(rotation=45)
plt.grid(alpha=0.2)

plt.tight_layout()
plt.savefig("daily_card_status_changes.png", dpi=300)
plt.close()