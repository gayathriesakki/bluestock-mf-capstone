# Mutual Fund Analytics Platform

## Data Dictionary

Database: bluestock_mf.db

This document describes the database tables and their columns.

## dim_benchmark

Stores benchmark index names.

| Column | Data Type | Primary Key |
|---|---|---|
| index_name | TEXT | Yes |

## dim_date

Stores calendar date information.

| Column | Data Type | Primary Key |
|---|---|---|
| date_key | TEXT | Yes |
| year | INTEGER | No |
| month | INTEGER | No |
| day | INTEGER | No |

## dim_fund

Stores mutual fund scheme details.

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| fund_house | TEXT | No |
| scheme_name | TEXT | No |
| category | TEXT | No |
| sub_category | TEXT | No |
| plan | TEXT | No |
| launch_date | TEXT | No |
| benchmark | TEXT | No |
| expense_ratio_pct | REAL | No |
| exit_load_pct | REAL | No |
| min_sip_amount | INTEGER | No |
| min_lumpsum_amount | INTEGER | No |
| fund_manager | TEXT | No |
| risk_category | TEXT | No |
| sebi_category_code | TEXT | No |

## dim_fund_house

Stores unique mutual fund house names.

| Column | Data Type | Primary Key |
|---|---|---|
| fund_house | TEXT | Yes |

## dim_investor

Stores investor demographic and KYC details.

| Column | Data Type | Primary Key |
|---|---|---|
| investor_id | TEXT | Yes |
| state | TEXT | No |
| city | TEXT | No |
| city_tier | TEXT | No |
| age_group | TEXT | No |
| gender | TEXT | No |
| annual_income_lakh | REAL | No |
| kyc_status | TEXT | No |

## dim_month

Stores year and month information.

| Column | Data Type | Primary Key |
|---|---|---|
| month_key | TEXT | Yes |
| year | INTEGER | No |
| month | INTEGER | No |

## dim_stock

Stores stock names, symbols and sectors.

| Column | Data Type | Primary Key |
|---|---|---|
| stock_symbol | TEXT | Yes |
| stock_name | TEXT | No |
| sector | TEXT | No |

## fact_aum

Stores Assets Under Management by fund house.

| Column | Data Type | Primary Key |
|---|---|---|
| date | TEXT | Yes |
| fund_house | TEXT | Yes |
| aum_lakh_crore | REAL | No |
| aum_crore | INTEGER | No |
| num_schemes | INTEGER | No |

## fact_benchmark_indices

Stores daily benchmark index closing values.

| Column | Data Type | Primary Key |
|---|---|---|
| date | TEXT | Yes |
| index_name | TEXT | Yes |
| close_value | REAL | No |

## fact_category_inflows

Stores monthly inflows by fund category.

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| category | TEXT | Yes |
| net_inflow_crore | REAL | No |

## fact_industry_folios

Stores monthly mutual fund folio statistics.

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| total_folios_crore | REAL | No |
| equity_folios_crore | REAL | No |
| debt_folios_crore | REAL | No |
| hybrid_folios_crore | REAL | No |
| others_folios_crore | REAL | No |

## fact_monthly_sip_inflows

Stores monthly SIP inflow statistics.

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| sip_inflow_crore | INTEGER | No |
| active_sip_accounts_crore | REAL | No |
| new_sip_accounts_lakh | REAL | No |
| sip_aum_lakh_crore | REAL | No |
| yoy_growth_pct | REAL | No |

## fact_nav

Stores daily Net Asset Value for mutual fund schemes.

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| date | TEXT | Yes |
| nav | REAL | No |

## fact_portfolio_holdings

Stores stocks held by mutual fund schemes.

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| stock_symbol | TEXT | Yes |
| portfolio_date | TEXT | Yes |
| stock_name | TEXT | No |
| sector | TEXT | No |
| weight_pct | REAL | No |
| market_value_cr | REAL | No |
| current_price_inr | REAL | No |

## fact_scheme_performance

Stores mutual fund scheme performance metrics.

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | INTEGER | Yes |
| return_1yr_pct | REAL | No |
| return_3yr_pct | REAL | No |
| return_5yr_pct | REAL | No |
| benchmark_3yr_pct | REAL | No |
| alpha | REAL | No |
| beta | REAL | No |
| sharpe_ratio | REAL | No |
| sortino_ratio | REAL | No |
| std_dev_ann_pct | REAL | No |
| max_drawdown_pct | REAL | No |
| aum_crore | INTEGER | No |
| expense_ratio_pct | REAL | No |
| morningstar_rating | INTEGER | No |
| risk_grade | TEXT | No |

## fact_transactions

Stores investor SIP, lumpsum and redemption transactions.

| Column | Data Type | Primary Key |
|---|---|---|
| transaction_id | INTEGER | Yes |
| investor_id | TEXT | No |
| amfi_code | INTEGER | No |
| transaction_date | TEXT | No |
| transaction_type | TEXT | No |
| amount_inr | INTEGER | No |
| payment_mode | TEXT | No |
