# Bluestock Fintech – Mutual Fund Analytics Platform

## Project Overview

The **Mutual Fund Analytics Platform** is a data analytics project developed as part of the Bluestock Fintech Capstone Internship.

The project focuses on collecting, cleaning, storing, analyzing, and visualizing Indian mutual fund data to generate meaningful insights for investors and business stakeholders.

It combines ETL processing, SQL database management, Exploratory Data Analysis, fund performance evaluation, advanced analytics, risk measurement, and dashboard development.

## Project Objectives

- Collect and process Indian mutual fund data.
- Build a structured database using SQLite.
- Perform Exploratory Data Analysis (EDA).
- Evaluate mutual fund performance using financial metrics.
- Analyze investor transactions and SIP behaviour.
- Calculate investment risk metrics.
- Generate business insights and visualizations.
- Develop an interactive Power BI dashboard.

## Dataset Overview

The project uses mutual fund and market-related datasets collected from sources including AMFI India and mfapi.in.

| Dataset | Description |
|---|---|
| Fund Master | Mutual fund scheme details |
| NAV History | Historical Net Asset Values |
| Benchmark Indices | Benchmark market data |
| Scheme Performance | Mutual fund performance information |
| Portfolio Holdings | Fund portfolio and sector holdings |
| AUM by Fund House | Assets Under Management |
| Monthly SIP Inflows | Monthly SIP investment trends |
| Category Inflows | Mutual fund category-wise inflows |
| Investor Transactions | Investor transaction records |
| Industry Folio Count | Industry folio statistics |

### Dataset Statistics

| Metric | Count |
|---|---:|
| Asset Management Companies (AMCs) | 10 |
| Mutual Fund Schemes | 40 |
| NAV Records | 46,000 |
| Investor Transaction Records | 32,778 |
| Portfolio Holding Records | 322 |
| Benchmark Records | 8,050 |

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas & NumPy | Data cleaning and manipulation |
| Matplotlib & Seaborn | Data visualization |
| Jupyter Notebook | Analysis and development |
| SQLite | Database management |
| SQL | Data querying |
| Power BI | Interactive dashboard development |
| Git & GitHub | Version control |

## Project Modules

### 1. Data Ingestion and ETL

- Collected mutual fund data from available data sources.
- Processed raw datasets.
- Cleaned and prepared datasets for analysis.
- Worked on NAV data fetching and AMFI scheme-code validation.
- Generated processed CSV datasets.

### 2. Database Development

- Created an SQLite database.
- Designed database tables and schema.
- Loaded processed datasets into database tables.
- Prepared SQL queries for analysis.
- Verified database integrity.

### 3. Exploratory Data Analysis (EDA)

**Notebook:** `EDA_Analysis.ipynb`

Performed exploratory analysis to understand mutual fund trends and investor behaviour.

**Key Analyses**
- NAV distribution and trends.
- AMC-wise AUM analysis.
- Monthly SIP inflow trends.
- Investor transaction analysis.
- Folio growth analysis.
- T30 and B30 investor distribution.
- Portfolio sector allocation.
- NAV correlation analysis.

**Key Findings**
- Monthly SIP inflows reached ₹31,002 crore in December 2025.
- Industry folios increased from 13.26 crore in January 2022 to 26.12 crore in December 2025.
- T30 SIP count: 13,123.
- B30 SIP count: 6,593.
- Banking was the highest-weight sector in the analyzed portfolio holdings.

### 4. Mutual Fund Performance Analytics

**Notebook:** `Performance_Analytics.ipynb`

Evaluated mutual fund performance using financial and statistical metrics.

**Analyses Included**
- CAGR comparison.
- Alpha and Beta analysis.
- Sharpe Ratio.
- Tracking Error.
- Benchmark comparison.
- Fund scorecard and ranking.

**Key Findings**
- Mirae Asset Large Cap Regular Growth achieved the highest fund score in the generated scorecard.
- The highest recorded Sharpe Ratio was approximately 1.4483.
- The highest recorded 3-year CAGR was approximately 35.10%.

### 5. Advanced Analytics and Risk Metrics

**Notebook:** `Advanced_Analytics.ipynb`

Implemented advanced analytics to understand fund risk, investor behaviour, and portfolio concentration.

**Analyses Included**
- Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Rolling Sharpe Ratio.
- SIP continuity analysis.
- Investor cohort analysis.
- Cohort retention analysis.
- Sector concentration using Herfindahl-Hirschman Index (HHI).
- Mutual fund recommendation logic.

**Key Findings**
- 4,762 SIP investors were analyzed.
- Active investors: 2,433.
- Discontinued investors: 1,213.
- At-risk investors: 1,116.
- SBI Small Cap Direct Growth recorded the highest downside VaR in the generated report.
- Axis Bluechip recorded the highest sector HHI among the analyzed funds.

### 6. Power BI Dashboard

Developed an interactive Power BI dashboard using the processed mutual fund datasets.

**Dashboard Pages**
- Industry Overview.
- Fund House and AUM Analysis.
- Mutual Fund Performance Analysis.
- Investor and SIP Insights.
- NAV Detail.

The dashboard is intended to help users understand mutual fund industry trends and compare fund performance.

## Project Structure

```text
bluestock_mf_capstone/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── EDA_Analysis.ipynb
│   ├── Performance_Analytics.ipynb
│   └── Advanced_Analytics.ipynb
│
├── scripts/
│   ├── correct_nav_fetch.py
│   ├── live_nav_fetch.py
│   ├── amfi_code_validation.py
│   ├── data_ingestion.py
│   └── fund_master_analysis.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── dashboard/
│   └── bluestock_mf.pbix
│
├── reports/
│   └── Advanced Analytics Reports
│
├── recommender.py
├── .gitignore
└── README.md
```

*Note: The structure above represents the intended organization. Keep only files and folders that actually exist in your repository.*

## How to Run the Project

1. Clone or download the GitHub repository.
2. Open the project folder in VS Code.
3. Install the required Python libraries.
4. Open the Jupyter notebooks.
5. Run the notebooks using the required datasets.
6. Open the SQLite database to explore the stored data.
7. Open the Power BI `.pbix` file to view the dashboard.

### Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn requests jupyter
```

## Project Outcomes

- Built a mutual fund analytics workflow using Python.
- Processed and analyzed multiple mutual fund datasets.
- Developed an SQLite database for structured data storage.
- Performed EDA and financial performance analysis.
- Generated advanced risk and investor behaviour insights.
- Developed visual reports and an interactive Power BI dashboard.

## Conclusion

The Bluestock Fintech Mutual Fund Analytics Platform brings together data engineering, financial analytics, and business intelligence to analyze Indian mutual fund data.

The project demonstrates practical applications of Python, SQL, statistical analysis, financial metrics, and Power BI in the financial technology domain.

## Author

**Gayathri Esakki**

Master's in Data Science

GitHub: [bluestock-mf-capstone](https://github.com/gayathriesakki/bluestock-mf-capstone)