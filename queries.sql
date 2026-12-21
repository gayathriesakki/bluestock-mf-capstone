
-- 1. Top 10 Mutual Funds by 1-Year Return
SELECT
    f.scheme_name,
    f.fund_house,
    f.category,
    p.return_1yr_pct
FROM fact_scheme_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_1yr_pct DESC
LIMIT 10;

-- 2. Average Fund Returns by Category
SELECT
    f.category,
    ROUND(AVG(p.return_1yr_pct), 2) AS avg_1yr_return,
    ROUND(AVG(p.return_3yr_pct), 2) AS avg_3yr_return,
    ROUND(AVG(p.return_5yr_pct), 2) AS avg_5yr_return
FROM fact_scheme_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
GROUP BY f.category;

-- 3. Transaction Summary by Transaction Type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;

-- 4. Monthly Transaction Trends
SELECT
    strftime('%Y-%m', transaction_date) AS month,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount_inr
FROM fact_transactions
GROUP BY month
ORDER BY month;

-- 5. Top 10 States by Investment Amount
SELECT
    i.state,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.amount_inr) AS total_investment_inr
FROM fact_transactions t
JOIN dim_investor i ON t.investor_id = i.investor_id
GROUP BY i.state
ORDER BY total_investment_inr DESC
LIMIT 10;

-- 6. Investor KYC Status Summary
SELECT
    i.kyc_status,
    COUNT(DISTINCT i.investor_id) AS total_investors,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.amount_inr) AS total_transaction_amount
FROM dim_investor i
LEFT JOIN fact_transactions t ON i.investor_id = t.investor_id
GROUP BY i.kyc_status;

-- 7. Latest AUM by Fund House
SELECT
    fund_house,
    aum_crore,
    aum_lakh_crore,
    num_schemes,
    date
FROM fact_aum
WHERE date = (SELECT MAX(date) FROM fact_aum)
ORDER BY aum_crore DESC;

-- 8. Monthly SIP Inflow Analysis
SELECT
    month,
    sip_inflow_crore,
    active_sip_accounts_crore,
    new_sip_accounts_lakh,
    yoy_growth_pct
FROM fact_monthly_sip_inflows
ORDER BY month;

-- 9. Total Net Inflows by Mutual Fund Category
SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow_crore
FROM fact_category_inflows
GROUP BY category
ORDER BY total_net_inflow_crore DESC;

-- 10. Top 10 Stocks by Portfolio Market Value
SELECT
    s.stock_name,
    s.stock_symbol,
    s.sector,
    COUNT(DISTINCT h.amfi_code) AS number_of_funds,
    ROUND(SUM(h.market_value_cr), 2) AS total_market_value_cr
FROM fact_portfolio_holdings h
JOIN dim_stock s ON h.stock_symbol = s.stock_symbol
GROUP BY s.stock_symbol, s.stock_name, s.sector
ORDER BY total_market_value_cr DESC
LIMIT 10;