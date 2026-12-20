# ============================================================
# Project: FinOpsFlow
# File: analysis.py
# Purpose: Analyse cloud spending and unit economics
# ============================================================

# Import pandas for data analysis.
import pandas as pd

# Load the cleaned dataset.
df = pd.read_csv("processed/cleaned_cloud_cost_data.csv")

#  Display the total number of records.
print("Total records:", len(df))

#  Calculate the total cloud expenditure.
total_cost = df["cost"].sum()
print("\nTotal Cloud Cost:", round(total_cost, 2))

#Calculate average cloud cost per record.
average_cost = df["cost"].mean()
print("Average Cloud Cost:", round(average_cost, 2))

#  Group costs by cloud provider.
provider_cost = df.groupby("cloud_provider")["cost"].sum()
print("\nCost by Cloud Provider:")
print(provider_cost.sort_values(ascending=False))

#Identify the most expensive cloud provider.
print("\nHighest Spending Provider:", provider_cost.idxmax())

#Group costs by cloud service.
service_cost = df.groupby("service")["cost"].sum()
print("\nCost by Cloud Service:")
print(service_cost.sort_values(ascending=False))

# Group costs by department.
department_cost = df.groupby("department")["cost"].sum()
print("\nCost by Department:")
print(department_cost.sort_values(ascending=False))

# Calculate total cloud cost by region.
region_cost = df.groupby("region")["cost"].sum()
print("\nCost by Region:")
print(region_cost.sort_values(ascending=False))

#  Calculate total transactions across the dataset.
total_transactions = df["transactions"].sum()
print("\nTotal Transactions:", total_transactions)

#Calculate cost per transaction.
if total_transactions > 0:
    cost_per_transaction = total_cost / total_transactions
    print("Cost Per Transaction:", round(cost_per_transaction, 6))
else:
    print("Cost per transaction cannot be calculated.")

#  Calculate total customers represented in each record.
total_customers = df["customer_count"].sum()
print("\nTotal Customer Count Across Records:", total_customers)

#  Calculate cost per customer-record.
if total_customers > 0:
    cost_per_customer_record = total_cost / total_customers
    print("Cost Per Customer-Record:", round(cost_per_customer_record, 6))

#  Convert the date field into datetime format.
df["date"] = pd.to_datetime(df["date"])

#  Group cloud expenditure by date.
daily_cost = df.groupby("date")["cost"].sum()
print("\nDaily Cloud Cost:")
print(daily_cost.head(10))

#  Calculate monthly cloud expenditure.
monthly_cost = df.groupby(df["date"].dt.to_period("M"))["cost"].sum()
print("\nMonthly Cloud Cost:")
print(monthly_cost)

# Find the highest daily cloud expenditure.
highest_daily_cost = daily_cost.idxmax()
print("\nHighest Spending Date:", highest_daily_cost)
print("Highest Daily Cost:", round(daily_cost.max(), 2))

#  Save provider and department summaries.
summary = pd.DataFrame({
    "Provider Cost": provider_cost,
    "Department Cost": department_cost
})
summary.to_csv("processed/cost_summary.csv")

#  Display a completion message.
print("\nCloud cost analysis completed successfully!")
