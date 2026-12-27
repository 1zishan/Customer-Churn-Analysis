# Customer Churn Analysis

## Project Overview
This project analyzes telecom customer data to identify
churn patterns and support customer retention strategies.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- VS Code

## Dataset Overview
- Total Customers: 7,043
- Total Columns: 21
- Missing Values After Cleaning: 0
- Duplicate Rows: 0

## Key Performance Indicators
- Total Customers: 7,043
- Churned Customers: 1,869
- Retained Customers: 5,174
- Churn Rate: 26.54%
- Retention Rate: 73.46%

## Key Business Insights
- Month-to-month contracts have a 42.71% churn rate.
- Fiber optic customers have a 41.89% churn rate.
- Electronic check users have a 45.29% churn rate.
- Churned customers have shorter average tenure.
- Churned customers have higher average monthly charges.

## Data Visualizations

### Customer Churn Distribution
![Churn Distribution](churn_distribution.png)

### Churn by Contract Type
![Contract Analysis](contract_churn.png)

### Churn by Internet Service
![Internet Analysis](internet_churn.png)

### Churn by Payment Method
![Payment Analysis](payment_churn.png)

## Business Recommendations
- Test incentives for long-term contracts.
- Investigate fiber optic customer satisfaction.
- Encourage convenient automatic payment methods.
- Improve engagement with new customers.
- Evaluate pricing and retention offers.

## Conclusion

The analysis identifies customer segments with higher
observed churn rates. These associations can support
retention strategies but do not establish causation.


## Dataset Source

- Dataset: IBM Telco Customer Churn
- Source: IBM-Labs GitHub Repository
- Repository License: Apache 2.0

[Download Original Dataset](https://github.com/IBM-Labs/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv)

Download the CSV file into the project folder
before running churn_analysis.py.

Credit: IBM-Labs for providing the dataset.

## Author
Zishan Solkar
Aspiring Data Analyst
