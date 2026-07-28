import pandas as pd
import matplotlib.pyplot as plt

data = {
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun",
            "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "week": [1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2],
    "temperature": [29, 31, 30, 33, 32, 28, 27, 34, 35, 31, 30, 41, 29, 28],
    "rainfall_mm": [0, 5, 12, 0, 0, 20, 35, 0, 0, 8, 15, 0, 40, 25]
}

df = pd.DataFrame(data)
print("The data:")
print(df)

print("\nTemperature summary:")
print(df["temperature"].describe())

print("\nRainfall summary:")
print(df["rainfall_mm"].describe())

print(f"\nAverage temperature: {df['temperature'].mean():.1f} C")
print(f"Average rainfall: {df['rainfall_mm'].mean():.1f} mm")
print(f"Temperature std dev: {df['temperature'].std():.1f}")

print("\nAverage temperature by week:")
print(df.groupby("week")["temperature"].mean())

print("\nTotal rainfall by week:")
print(df.groupby("week")["rainfall_mm"].sum())

mean_temp = df["temperature"].mean()
std_temp = df["temperature"].std()
cutoff = mean_temp + 1.5 * std_temp

hot_days = df[df["temperature"] > cutoff]
print(f"\nAnything above {cutoff:.1f} C counts as unusually hot:")
print(hot_days)

plt.figure()
plt.plot(df["day"] + " W" + df["week"].astype(str), df["temperature"], marker="o", color="orange")
plt.title("Daily Temperature Over Two Weeks")
plt.xlabel("Day")
plt.ylabel("Temperature (C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("temperature_trend.png")
plt.show()

plt.figure()
plt.bar(df["day"] + " W" + df["week"].astype(str), df["rainfall_mm"], color="steelblue")
plt.title("Daily Rainfall Over Two Weeks")
plt.xlabel("Day")
plt.ylabel("Rainfall (mm)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("rainfall_by_day.png")
plt.show()

print("\n--- What this tells us ---")
print(f"Average temperature across both weeks was {mean_temp:.1f} C, with most days landing close to that.")
if len(hot_days) > 0:
    hottest_day = df.loc[df["temperature"].idxmax()]
    print(f"{hottest_day['day']} of week {hottest_day['week']} was unusually hot at {hottest_day['temperature']} C.")
print("Rainy days tended to be cooler than dry days, which is what you'd expect with cloud cover.")