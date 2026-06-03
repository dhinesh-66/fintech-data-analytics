-- 1 Top 5 funds by AUM
SELECT scheme_name, aum_crore
FROM scheme_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2 Average NAV per fund
SELECT amfi_code, AVG(nav)
FROM nav_history
GROUP BY amfi_code;

-- 3 SIP inflow trend
SELECT month, sip_inflow_crore
FROM monthly_sip_inflows;

-- 4 Transactions by state
SELECT state, COUNT(*) total_transactions
FROM investor_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- 5 Funds with expense ratio < 1%
SELECT scheme_name, expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1;

-- 6 Highest Sharpe Ratio
SELECT scheme_name, sharpe_ratio
FROM scheme_performance
ORDER BY sharpe_ratio DESC
LIMIT 10;

-- 7 Highest Return Funds
SELECT scheme_name, return_5yr_pct
FROM scheme_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;

-- 8 Redemption Amount by State
SELECT state, SUM(amount_inr)
FROM investor_transactions
WHERE transaction_type='Redemption'
GROUP BY state;

-- 9 Average Expense Ratio by Category
SELECT category, AVG(expense_ratio_pct)
FROM scheme_performance
GROUP BY category;

-- 10 Portfolio Sector Allocation
SELECT sector, SUM(weight_pct)
FROM portfolio_holdings
GROUP BY sector
ORDER BY SUM(weight_pct) DESC;