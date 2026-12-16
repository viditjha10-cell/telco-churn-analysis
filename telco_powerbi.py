# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW telco_powerbi AS
# MAGIC SELECT
# MAGIC   customerID,
# MAGIC   gender,
# MAGIC   SeniorCitizen,
# MAGIC   Partner,
# MAGIC   Dependents,
# MAGIC   tenure,
# MAGIC   CASE WHEN tenure <= 12 THEN '0-12 months'
# MAGIC        WHEN tenure <= 24 THEN '13-24 months'
# MAGIC        ELSE '25+ months' END                    AS tenure_group,
# MAGIC   PhoneService,
# MAGIC   InternetService,
# MAGIC   Contract,
# MAGIC   PaperlessBilling,
# MAGIC   PaymentMethod,
# MAGIC   MonthlyCharges,
# MAGIC   CAST(NULLIF(TRIM(TotalCharges), '') AS DOUBLE) AS TotalCharges,
# MAGIC   Churn,
# MAGIC   CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END    AS churned,
# MAGIC   CASE WHEN InternetService = 'No' THEN 'No internet service' ELSE InternetService END
# MAGIC FROM telco.telco_churn;
# MAGIC
# MAGIC
# MAGIC
# MAGIC
# MAGIC