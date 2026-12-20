# ============================================================
# Project: FinOpsFlow
# File: analysis.py
# Purpose: Analyse cloud spending and unit economics
# ============================================================

# Comment 1: Import pandas for data analysis.
import pandas as pd

# Comment 2: Load the cleaned dataset.
df = pd.read_csv("processed/cleaned_cloud_cost_data.csv")

# Comment 3: Display the total number of records.
print("Total records:", len(df))

# Comment 4: Calculate the total cloud expenditure.
total_cost = df["cost"].sum()
print("\nTotal Cloud Cost:", round(total_cost, 2))

# Comment 5: Calculate average cloud cost per record.
average_cost = df["cost"].mean()
print("Average Cloud Cost:", round(average_cost, 2))

# Comment 6: Group costs by cloud provider.
provider_cost = df.groupby("cloud_provider")["cost"].sum()
print("\nCost by Cloud Provider:")
print(provider_cost.sort_values(ascending=False))

# Comment 7: Identify the most expensive cloud provider.
print("\nHighest Spending Provider:", provider_cost.idxmax())

# Comment 8: Group costs by cloud service.
service_cost = df.groupby("service")["cost"].sum()
print("\nCost by Cloud Service:")
print(service_cost.sort_values(ascending=False))

# Comment 9: Group costs by department.
department_cost = df.groupby("department")["cost"].sum()
print("\nCost by Department:")
print(department_cost.sort_values(ascending=False))

# Comment 10: Calculate total cloud cost by region.
region_cost = df.groupby("region")["cost"].sum()
print("\nCost by Region:")
print(region_cost.sort_values(ascending=False))

# Comment 11: Calculate total transactions across the dataset.
total_transactions = df["transactions"].sum()
print("\nTotal Transactions:", total_transactions)

# Comment 12: Calculate cost per transaction.
if total_transactions > 0:
    cost_per_transaction = total_cost / total_transactions
    print("Cost Per Transaction:", round(cost_per_transaction, 6))
else:
    print("Cost per transaction cannot be calculated.")

# Comment 13: Calculate total customers represented in each record.
total_customers = df["customer_count"].sum()
print("\nTotal Customer Count Across Records:", total_customers)

# Comment 14: Calculate cost per customer-record.
if total_customers > 0:
    cost_per_customer_record = total_cost / total_customers
    print("Cost Per Customer-Record:", round(cost_per_customer_record, 6))

# Comment 15: Convert the date field into datetime format.
df["date"] = pd.to_datetime(df["date"])

# Comment 16: Group cloud expenditure by date.
daily_cost = df.groupby("date")["cost"].sum()
print("\nDaily Cloud Cost:")
print(daily_cost.head(10))

# Comment 17: Calculate monthly cloud expenditure.
monthly_cost = df.groupby(df["date"].dt.to_period("M"))["cost"].sum()
print("\nMonthly Cloud Cost:")
print(monthly_cost)

# Comment 18: Find the highest daily cloud expenditure.
highest_daily_cost = daily_cost.idxmax()
print("\nHighest Spending Date:", highest_daily_cost)
print("Highest Daily Cost:", round(daily_cost.max(), 2))

# Comment 19: Save provider and department summaries.
summary = pd.DataFrame({
    "Provider Cost": provider_cost,
    "Department Cost": department_cost
})
summary.to_csv("processed/cost_summary.csv")

# Comment 20: Display a completion message.
print("\nCloud cost analysis completed successfully!")