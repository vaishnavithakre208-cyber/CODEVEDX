import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("mobile_sales.csv")

print("Mobile Sales Data")
print(data)

data["Revenue"] = data["Price"] * data["Units_Sold"]

print("\nTotal Revenue:", data["Revenue"].sum())

print("Average Phone Price:", data["Price"].mean())

highest = data.loc[data["Units_Sold"].idxmax()]
print("\nMost Sold Phone")
print(highest)

expensive = data.loc[data["Price"].idxmax()]
print("\nHighest Priced Phone")
print(expensive)

brand_sales = data.groupby("Brand")["Units_Sold"].sum()

print("\nBrand-wise Units Sold")
print(brand_sales)

plt.bar(brand_sales.index, brand_sales.values)
plt.title("Brand-wise Mobile Sales")
plt.xlabel("Brand")
plt.ylabel("Units Sold")
plt.xticks(rotation=45)
plt.show()

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Rows:", data.duplicated().sum())