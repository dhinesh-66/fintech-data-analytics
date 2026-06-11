# Bluestock Mutual Fund Analytics Capstone

## Overview

This project is an end-to-end data analytics solution for analyzing Mutual Fund industry data. It covers data ingestion, cleaning, SQL database design, exploratory data analysis, financial performance metrics, risk analysis, and an interactive Power BI dashboard.

The project demonstrates practical skills in Python, Pandas, SQL, Power BI, and Git/GitHub.

---

## Objectives

- Build a complete ETL pipeline for mutual fund datasets
- Perform exploratory data analysis and visualization
- Calculate fund performance and risk metrics
- Create an interactive Power BI dashboard
- Generate advanced analytics and investor insights



## Project Structure


fintech-data-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Ingestion.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_Fund_Performance.ipynb
│   └── 05_Advanced_Analytics.ipynb
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── reports/
│   ├── var_cvar_report.csv
│   ├── rolling_sharpe_chart.png
│   ├── hhi_report.csv
│   ├── sharpe_ratio.csv
│   ├── sortino_ratio.csv
│   ├── alpha_beta.csv
│   └── benchmark_comparison.png
│
├── dashboard/
│   └── bluestock_mf_dashboard.pbix
│
├── recommender.py
├── run_pipeline.py
└── README.md




## Dataset Description

The project uses 10 mutual fund datasets covering:

- Fund Master
- NAV History
- AUM by Fund House
- Monthly SIP Inflows
- Category Inflows
- Industry Folio Count
- Scheme Performance
- Investor Transactions
- Portfolio Holdings
- Benchmark Indices

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- SQLAlchemy
- SQLite
- Jupyter Notebook
- Power BI
- Git & GitHub

---

## Key Analytics

### Performance Metrics

- CAGR
- Alpha
- Beta
- Sharpe Ratio
- Sortino Ratio
- Maximum Drawdown

### Risk Metrics

- Historical VaR (95%)
- Conditional VaR (CVaR)
- Rolling 90-Day Sharpe Ratio
- Sector HHI Concentration

### Investor Analytics

- Cohort Analysis
- SIP Continuity Analysis
- Fund Recommendation Engine

---

## Dashboard Pages

### Industry Overview

- Total AUM
- SIP Inflows
- Total Folios
- Total Schemes
- Industry Trends

### Fund Performance

- Risk vs Return Scatter Plot
- NAV Trends
- Fund Comparison

### Investor Analytics

- State-wise Investments
- Transaction Distribution
- Age Group Analysis

### SIP & Market Trends

- Monthly SIP Trends
- Category Inflows
- Market Analysis

---

## Key Findings

- Mutual fund AUM showed consistent growth across the study period.
- SIP inflows demonstrated increasing investor participation.
- Higher Sharpe ratio funds generally delivered better risk-adjusted returns.
- Sector concentration varied significantly across equity schemes.
- Investor cohort analysis revealed increasing average investment amounts for newer cohorts.

---

## How to Run

### Clone Repository

```bash
git clone https://github.com/dhinesh-66/fintech-data-analytics.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Execute Project

Run the notebooks in order:

1. Data Ingestion
2. Data Cleaning
3. Exploratory Data Analysis
4. Fund Performance Analytics
5. Advanced Analytics

Open the Power BI dashboard:

```
dashboard/bluestock_mf_dashboard.pbix
```

---

## Deliverables

- Cleaned Datasets
- SQLite Database
- SQL Scripts
- Power BI Dashboard
- Advanced Analytics Notebook
- Risk Reports
- Interactive Visualizations

---

## Future Improvements

- Live NAV API Integration
- Machine Learning Fund Recommendation
- Portfolio Optimization
- Real-time Dashboard Refresh
- Cloud Deployment

---

## Author

**Dhinesh Kumar**

GitHub: https://github.com/dhinesh-66

---

## License

This project is created for educational and portfolio purposes.