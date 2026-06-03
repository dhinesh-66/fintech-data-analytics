# Data Dictionary

## 01_fund_master.csv

| Column | Data Type | Description |
|----------|----------|----------|
| amfi_code | Integer | Unique AMFI scheme code |
| fund_house | Text | Mutual fund company name |
| scheme_name | Text | Name of the mutual fund scheme |
| category | Text | Equity or Debt |
| risk_category | Text | Risk level of the scheme |

Source: AMFI / Bluestock Dataset

---

## 02_nav_history.csv

| Column | Data Type | Description |
|----------|----------|----------|
| amfi_code | Integer | Scheme code |
| date | Date | NAV date |
| nav | Float | Net Asset Value |

Source: mfapi.in    