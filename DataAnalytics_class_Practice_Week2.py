import matplotlib.pyplot as plt
import pandas as pd

orders = pd.DataFrame({
    "order": ["O01", "O02", "O03", "O04", "O05", "O06", "O07", "O08"],
    "method": ["Standard", "Express", "Standard", "Express",
               "Standard", "Express", "Standard", "Express"],
    "items": [1, 2, 3, 4, 2, 1, 4, 3],
    "value": [12, 23, 31, 38, None, 15, 42, 29],
    "delivery_days": [4, 1, 3, 2, 5, 2, 4, 1],
    "rating": ["Fair", "Excellent", "Good", "Good",
               "Poor", "Good", "Fair", "Excellent"],
    "late": ["Yes", "No", "No", "No", "Yes", "No", "Yes", "No"]
})

print(orders.head())               # Show the first five rows
print(orders.dtypes)               # Check the type of each column
print(orders.isna().sum())         # Count missing values in each column
print(orders["value"].mean())      # Average the known order values



summary = orders.groupby("method")["delivery_days"].agg(
    ["count", "mean", "median", "std"]
)

print(summary.round(2))

summary["mean"].plot(kind="bar", rot=0)
plt.xlabel("Delivery method")
plt.ylabel("Mean delivery time (days)")
plt.title("Mean delivery time by method")
plt.show()

pairs = orders[["items", "value"]].dropna()

correlation = pairs["items"].corr(pairs["value"])

print("Orders with both values:", len(pairs))
print("Pearson correlation:", round(correlation, 3))

pairs.plot(kind="scatter", x="items", y="value")
plt.xlabel("Number of items")
plt.ylabel("Order value ($)")
plt.title("Item count and order value")
plt.show()
