import pandas as pd
import matplotlib.pyplot as plt

data = {
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "apples": [20, 25, 18, 30, 28, 40, 35],
    "bananas": [15, 20, 22, 18, 25, 30, 28],
    "oranges": [10, 12, 8, 15, 14, 20, 18]
}

df = pd.DataFrame(data)
print(df)

colors = {"apples": "#e63946", "bananas": "#f4a300", "oranges": "#f77f00"}

plt.figure(figsize=(7, 4))
plt.plot(df["day"], df["apples"], marker="o", color=colors["apples"], label="Apples")
plt.plot(df["day"], df["bananas"], marker="o", color=colors["bananas"], label="Bananas")
plt.plot(df["day"], df["oranges"], marker="o", color=colors["oranges"], label="Oranges")
plt.title("Fruit Sales Over the Week")
plt.xlabel("Day")
plt.ylabel("Units Sold")
plt.legend()
plt.tight_layout()
plt.savefig("sales_trend_line_chart.png")
plt.show()

totals = df[["apples", "bananas", "oranges"]].sum()
plt.figure(figsize=(6, 4))
plt.bar(totals.index, totals.values, color=[colors[f] for f in totals.index])
plt.title("Total Units Sold This Week")
plt.xlabel("Fruit")
plt.ylabel("Total Units Sold")
plt.tight_layout()
plt.savefig("weekly_totals_bar_chart.png")
plt.show()

plt.figure(figsize=(5, 5))
plt.pie(
    totals.values,
    labels=totals.index,
    colors=[colors[f] for f in totals.index],
    autopct="%1.0f%%",
    startangle=90
)
plt.title("Share of Total Sales by Fruit")
plt.tight_layout()
plt.savefig("sales_share_pie_chart.png")
plt.show()

print("\n--- Why each chart was chosen ---")
print("Line chart -> shows how sales change day by day (a trend over time).")
print("Bar chart  -> compares total sales between fruits (side-by-side comparison).")
print("Pie chart  -> shows each fruit's share of total sales (parts of a whole).")
print("\nAll three charts use the same color per fruit, so they're easy to read together.")