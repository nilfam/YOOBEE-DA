import pandas as pd

sales = pd.DataFrame({
    "month": ["January", "February", "March", "April", "May", "June"],
    "revenue": [80000, 85000, 82000, 95000, 110000, 130000],
    "products_sold": [400, 420, 410, 450, 500, 550]
})

# Part A: Data analysis
total_revenue = sales["revenue"].sum()
average_revenue = sales["revenue"].mean()
highest_month = sales.loc[sales["revenue"].idxmax(), "month"]
lowest_month = sales.loc[sales["revenue"].idxmin(), "month"]
total_products = sales["products_sold"].sum()

sales["revenue_per_product"] = sales["revenue"] / sales["products_sold"]

january = sales.iloc[0]
february = sales.iloc[1]
march = sales.iloc[2]
june = sales.iloc[-1]

revenue_increase = (june["revenue"] - january["revenue"]) / january["revenue"] * 100

print("PART A: DATA ANALYSIS")
print(f"Total revenue: NZ${total_revenue:,.2f}")
print(f"Average monthly revenue: NZ${average_revenue:,.2f}")
print("Highest-revenue month:", highest_month)
print("Lowest-revenue month:", lowest_month)
print("Total products sold:", total_products)
print(f"Revenue increase from January to June: {revenue_increase:.2f}%")

print("\nAverage revenue per product by month (NZD)")
print(sales[["month", "revenue_per_product"]].round(2).to_string(index=False))

# Part B: Identify trends
# diff() subtracts the previous month's revenue from the current month's.
sales["revenue_change"] = sales["revenue"].diff()
monthly_changes = sales["revenue_change"].dropna()

increased_every_month = (monthly_changes > 0).all()
decline_months = sales.loc[sales["revenue_change"] < 0, "month"]

feb_to_mar_change = march["revenue"] - february["revenue"]
feb_to_mar_percent = feb_to_mar_change / february["revenue"] * 100

products_increased = june["products_sold"] > january["products_sold"]
revenue_per_product_increased = (
    june["revenue_per_product"] > january["revenue_per_product"]
)

print("\nPART B: SALES TRENDS")
print("Did revenue increase every month?", increased_every_month)
print("Month(s) with a revenue decline:", ", ".join(decline_months))
print(f"February to March revenue change: {feb_to_mar_change:,.0f} NZD")
print(f"February to March percentage change: {feb_to_mar_percent:.2f}%")
print("Did products sold increase from January to June?", products_increased)
print("Did revenue per product increase?", revenue_per_product_increased)

# Part C: Business interpretation
# Finding 1: Revenue rose from NZ$80,000 in January to NZ$130,000
# in June, an increase of 62.5%.
# Finding 2: March was the only month with a revenue decline.
# Revenue fell by NZ$3,000, or 3.53%, compared with February.
# Finding 3: Products sold rose from 400 to 550, and average
# revenue per product rose from NZ$200.00 to NZ$236.36.

# Both higher sales volume and higher average revenue per product
# contributed to the increase in revenue from January to June.
# Product-level data would help explain whether the change in
# revenue per product came from prices or from the mix of products sold.

# Recommendation 1: Review March's product-level sales, stock levels
# and promotions to investigate the decline.
# Recommendation 2: Use product-level sales data to identify products
# with strong demand and test whether holding more stock improves sales.
