# Telco Customer Churn Analysis

An analysis of customer churn for a telecom company, using SQL in Databricks and a Power BI dashboard.

## Business problem

Customers are leaving, and each one costs the company monthly revenue. This project finds out who is most likely to leave and which retention offers are worth testing.

## Dataset

IBM Telco Customer Churn dataset (Kaggle): 7,043 customers with demographics, services, contract type, payment method, and a churn flag.  
Source: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

## Key findings

- **Overall churn is 26.5%**, costing about $139,131 in monthly revenue.
- **Contract type matters most.** Month-to-month customers churn at 42.7%, compared with 2.8% on two-year contracts.
- **New customers leave first.** Customers in their first year churn at 47.4%, compared with 14.0% after two years.
- **Electronic check users churn most** (45.3%), while automatic payments churn much less (15.2% to 16.7%).
- **Fiber optic customers churn at 41.9%**, more than twice the rate of DSL customers (19.0%).
- **Customers without online security or tech support churn at 49%**, compared with 9% for those who have them. Bundling these services is a retention offer worth testing.

## Dashboard

![Telco Customer Churn Dashboard](images/dashboard.png)

## Repository contents

- `telco_customer_churn.dbquery.ipynb`: SQL analysis notebook and view creation queries (Databricks SQL)
- `telco_powerbi.py`: Data preparation script for the Power BI view
- `images/dashboard.png`: Screenshot of the Power BI dashboard

## How to run

1. Download the dataset from Kaggle and upload it to Databricks as `telco_churn`.
2. Run the queries in `telco_customer_churn.dbquery.ipynb` (or `telco_powerbi.py`) to create the `telco_powerbi` view.
3. Connect Power BI Desktop to the `telco_powerbi` view to explore the dashboard metrics.

## Tools

Databricks SQL, Python, Power BI (DAX), GitHub
