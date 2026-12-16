# Telco Customer Churn Analysis

An analysis of customer churn for a telecom company, using SQL in Databricks, Python data prep, and a Power BI dashboard.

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

## Data cleaning & transformation

- **Data types & blank charges:** Cast numeric fields (`tenure`, `MonthlyCharges`, `TotalCharges`) cleanly and handled blank/whitespace `TotalCharges` strings (which typically occur on brand-new `tenure = 0` accounts) before aggregation.
- **Standardized flags & categories:** Normalized binary/categorical fields (such as `Churn` flags, contract types, internet/add-on services, and payment methods) so cohort and segment groupings stay consistent across SQL and Power BI.
- **Tenure & service groupings:** Grouped customer tenure into lifecycle buckets (such as first-year vs. multi-year cohorts) and summarized add-on coverage (online security and tech support) to isolate high-risk segments.
- **Reporting view (`telco_powerbi`):** Prepared a clean analytical view/dataset via `telco_customer_churn.dbquery.ipynb` and `telco_powerbi.py` so Power BI reports against pre-shaped fields without heavy raw-table cleanup on every visual refresh.

## Key Power BI DAX metrics

```dax
Total Customers = COUNTROWS('telco_powerbi')

Churned Customers =
CALCULATE(
    COUNTROWS('telco_powerbi'),
    'telco_powerbi'[Churn] = "Yes"
)

Churn Rate % =
DIVIDE(
    [Churned Customers],
    [Total Customers],
    0
)

Monthly Revenue at Risk =
CALCULATE(
    SUM('telco_powerbi'[MonthlyCharges]),
    'telco_powerbi'[Churn] = "Yes"
)

Avg Monthly Charges = AVERAGE('telco_powerbi'[MonthlyCharges])

Total Charges (Cleaned) = SUM('telco_powerbi'[TotalCharges])
