import pandas as pd

df = pd.read_csv("Telco-Customer-Churn.csv")

print(df.head())
# Check dataset size
print(df.shape)

# Check column names
print(df.columns)

# Check data types
df.info()

# Check missing values
print(df.isnull().sum())
# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Check duplicate records
print("Duplicate Rows:", df.duplicated().sum())
# Inspect missing TotalCharges records
print(df.loc[df["TotalCharges"].isnull(),
             ["customerID", "tenure", "TotalCharges"]])
# Handle missing charges for zero-tenure customers
mask = df["TotalCharges"].isnull() & (df["tenure"] == 0)
df.loc[mask, "TotalCharges"] = 0

# Verify missing values
print("Remaining Missing Values:")
print(df.isnull().sum())

# Check dataset size
print("Dataset Shape:", df.shape)
# Customer Churn KPIs
total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
retained_customers = (df["Churn"] == "No").sum()

churn_rate = (churned_customers / total_customers) * 100

print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print("Churn Rate:", round(churn_rate, 2), "%")
# Churn rate by contract type
contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn by Contract Type:")
print(contract_churn.round(2))
# Churn rate by internet service
internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn by Internet Service:")
print(internet_churn.round(2))
# Churn rate by payment method
payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100

print("Churn by Payment Method:")
print(payment_churn.round(2))
# Average tenure by churn status
tenure_analysis = df.groupby("Churn")["tenure"].mean()

print("Average Customer Tenure:")
print(tenure_analysis.round(2))
# Average monthly charges by churn status
charges_analysis = df.groupby("Churn")["MonthlyCharges"].mean()

print("Average Monthly Charges:")
print(charges_analysis.round(2))
# Data Visualization
import matplotlib.pyplot as plt

# Chart 1: Customer Churn Distribution
df["Churn"].value_counts().plot(
    kind="pie",
    autopct="%1.2f%%",
    labels=["Retained", "Churned"]
)

plt.title("Customer Churn Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("churn_distribution.png")
plt.close()

# Chart 2: Churn by Contract
contract_churn["Yes"].plot(kind="bar")
plt.title("Churn Rate by Contract Type")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("contract_churn.png")
plt.close()

# Chart 3: Churn by Internet Service
internet_churn["Yes"].plot(kind="bar")
plt.title("Churn Rate by Internet Service")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("internet_churn.png")
plt.close()

# Chart 4: Churn by Payment Method
payment_churn["Yes"].plot(kind="barh")
plt.title("Churn Rate by Payment Method")
plt.xlabel("Churn Rate (%)")
plt.tight_layout()
plt.savefig("payment_churn.png")
plt.close()

print("All Charts Saved Successfully!")
# Export cleaned dataset
df.to_csv("cleaned_customer_churn.csv", index=False)

print("Cleaned Dataset Saved Successfully!")
print("Final Dataset Shape:", df.shape)
print("Total Missing Values:", df.isnull().sum().sum())
# Final Business Insights
print("\nFINAL BUSINESS INSIGHTS")

print("1. Overall churn rate is 26.54%.")
print("2. Month-to-month contracts have the highest churn rate.")
print("3. Fiber optic customers have the highest internet service churn rate.")
print("4. Electronic check users have the highest payment method churn rate.")
print("5. Churned customers have shorter average tenure.")
print("6. Churned customers have higher average monthly charges.")

print("\nCUSTOMER CHURN ANALYSIS COMPLETED!")