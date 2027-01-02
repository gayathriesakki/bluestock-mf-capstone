
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Image, Table, TableStyle
)

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "final_submission" / "Bluestock_MF_Final_Report.pdf"
CHARTS = ROOT / "outputs" / "EDA_Charts"
REPORTS = ROOT / "reports"

doc = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=48,
    leftMargin=48,
    topMargin=50,
    bottomMargin=50
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontSize=25,
    leading=32,
    alignment=1,
    textColor=colors.HexColor("#17365D")
))

styles.add(ParagraphStyle(
    name="SectionTitle",
    parent=styles["Heading1"],
    fontSize=17,
    leading=22,
    spaceAfter=16,
    textColor=colors.HexColor("#17365D")
))

styles.add(ParagraphStyle(
    name="BodyTextCustom",
    parent=styles["BodyText"],
    fontSize=10,
    leading=15,
    spaceAfter=9
))

story = []


def para(text):
    story.append(
        Paragraph(text, styles["BodyTextCustom"])
    )


def heading(text):
    story.append(
        Paragraph(text, styles["SectionTitle"])
    )


# Modified chart function:
# First checks EDA_Charts, then reports folder.

def chart(filename, width=6.1*inch, height=3.5*inch):

    path = CHARTS / filename

    if not path.exists():
        path = REPORTS / filename

    if path.exists():

        img = Image(str(path))

        ratio = min(
            width / img.imageWidth,
            height / img.imageHeight
        )

        img.drawWidth = img.imageWidth * ratio
        img.drawHeight = img.imageHeight * ratio

        story.append(Spacer(1, 8))
        story.append(img)
        story.append(Spacer(1, 8))

    else:
        para(f"Chart not available: {filename}")


def table(data):

    t = Table(data, repeatRows=1)

    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    story.append(t)


# PAGE 1 - COVER

story.append(Spacer(1, 1.3*inch))

story.append(Paragraph(
    "BLUESTOCK FINTECH",
    styles["CoverTitle"]
))

story.append(Spacer(1, 18))

story.append(Paragraph(
    "MUTUAL FUND ANALYTICS PLATFORM",
    styles["CoverTitle"]
))

story.append(Spacer(1, 25))

story.append(Paragraph(
    "FINAL CAPSTONE PROJECT REPORT",
    ParagraphStyle(
        "Sub",
        parent=styles["Heading2"],
        alignment=1,
        fontSize=16
    )
))

story.append(Spacer(1, 1.0*inch))

story.append(Paragraph(
    "Prepared by: Gayathri Esakki",
    ParagraphStyle(
        "Author",
        parent=styles["Normal"],
        alignment=1,
        fontSize=13
    )
))

story.append(Spacer(1, 10))

story.append(Paragraph(
    "Master's in Data Science | January 2027",
    ParagraphStyle(
        "Date",
        parent=styles["Normal"],
        alignment=1
    )
))

story.append(PageBreak())


# PAGE 2 - EXECUTIVE SUMMARY

heading("1. Executive Summary")

para(
    "This project develops a Mutual Fund Analytics Platform for "
    "analysing Indian mutual fund data. It combines data ingestion, "
    "cleaning, database modelling, exploratory analysis, performance "
    "measurement, risk analysis and investor behaviour insights."
)

para(
    "The platform uses Python-based data processing, a SQLite database "
    "organised using a star schema, analytical notebooks and a Power BI "
    "dashboard."
)

para(
    "The analysis covers 40 mutual fund schemes across 10 fund houses. "
    "The NAV dataset contains approximately 46,000 records, while the "
    "transaction dataset contains 32,778 records."
)

para(
    "Key outputs include fund scorecards, CAGR, Sharpe Ratio, Alpha, "
    "Beta, maximum drawdown, tracking error, VaR, CVaR, investor cohorts, "
    "SIP continuity and sector concentration."
)

story.append(PageBreak())


# PAGE 3 - INTRODUCTION

heading("2. Project Introduction")

para(
    "Mutual funds generate large volumes of financial and investor data. "
    "Analysing this information helps understand fund performance, risk, "
    "asset allocation and investor participation."
)

para(
    "The project aims to transform raw mutual fund datasets into "
    "structured and useful analytical outputs. It provides a consolidated "
    "workflow from raw data ingestion to dashboard-based reporting."
)

heading("Problem Statement")

para(
    "The challenge is to integrate multiple datasets, maintain data "
    "quality, design a relational database and calculate meaningful "
    "performance and risk indicators for mutual fund schemes."
)

heading("Project Scope")

para(
    "The scope includes Indian mutual fund schemes, NAV history, "
    "benchmark indices, fund-house AUM, portfolio holdings, SIP inflows, "
    "folio counts and investor transaction records."
)

story.append(PageBreak())


# PAGE 4 - OBJECTIVES

heading("3. Project Objectives")

objectives = [
    "Collect and organise mutual fund datasets.",
    "Clean and validate fund and NAV information.",
    "Build a structured SQLite database.",
    "Perform exploratory data analysis using Python.",
    "Calculate fund performance and risk metrics.",
    "Analyse investor behaviour and SIP continuity.",
    "Develop an interactive Power BI dashboard.",
    "Communicate findings through reports and visualisations."
]

for item in objectives:
    para("• " + item)

heading("Technology Stack")

table([
    ["Area", "Tools"],
    ["Programming", "Python"],
    ["Data processing", "Pandas, NumPy"],
    ["Visualisation", "Matplotlib, Seaborn, Plotly"],
    ["Database", "SQLite, SQLAlchemy"],
    ["Analytics", "SciPy, Jupyter Notebook"],
    ["Dashboard", "Microsoft Power BI"],
    ["Version control", "Git and GitHub"]
])

story.append(PageBreak())


# PAGE 5 - DATA SOURCES

heading("4. Data Sources and Dataset Overview")

para(
    "The project uses mutual fund information from AMFI India and NAV "
    "information retrieved through the MFAPI service. Additional project "
    "datasets cover AUM, benchmarks, holdings, SIP inflows and investor "
    "activity."
)

table([
    ["Dataset", "Description"],
    ["Fund Master", "Scheme and fund-house details"],
    ["NAV History", "Historical Net Asset Values"],
    ["Benchmark Indices", "Benchmark index observations"],
    ["Scheme Performance", "Scheme-level performance information"],
    ["Portfolio Holdings", "Underlying stock holdings"],
    ["AUM", "Assets under management"],
    ["Monthly SIP Inflows", "Monthly SIP investment trends"],
    ["Category Inflows", "Category-level fund inflows"],
    ["Investor Transactions", "Investor transaction records"],
    ["Industry Folios", "Industry folio information"]
])

para(
    "The project directory contains 21 raw files and 10 cleaned CSV "
    "datasets in the processed data folder."
)

story.append(PageBreak())


# PAGE 6 - ETL

heading("5. ETL Pipeline Design")

para(
    "The ETL workflow consists of data extraction, transformation and "
    "loading. Raw CSV datasets are read using Pandas and prepared for "
    "analysis."
)

para(
    "Transformation activities include data type handling, validation, "
    "cleaning and preparation of structured datasets. Additional NAV "
    "records are retrieved through MFAPI scripts."
)

para(
    "The processed datasets are loaded into SQLite tables. Database "
    "integrity and foreign key checks are performed after loading."
)

heading("Pipeline Execution")

para(
    "The project includes a run_pipeline.py master execution script. "
    "It initialises and loads the database when the database file is "
    "absent. When an existing database is detected, it skips reloading "
    "to avoid duplicate records and performs verification."
)

story.append(PageBreak())


# PAGE 7 - DATABASE

heading("6. Database Design")

para(
    "The SQLite database follows a star-schema-oriented design with "
    "dimension and fact tables."
)

table([
    ["Table Type", "Tables"],
    ["Dimension", "dim_fund, dim_investor, dim_date, dim_month"],
    ["Dimension", "dim_fund_house, dim_stock, dim_benchmark"],
    ["Fact", "fact_transactions, fact_nav, fact_aum"],
    ["Fact", "fact_monthly_sip_inflows, fact_category_inflows"],
    ["Fact", "fact_industry_folios, fact_portfolio_holdings"],
    ["Fact", "fact_scheme_performance, fact_benchmark_indices"]
])

para(
    "The schema contains 7 dimension tables and 9 fact tables. "
    "Database verification returned an integrity status of OK, with "
    "no foreign key errors in the recorded verification run."
)

story.append(PageBreak())


# PAGE 8 - EDA

heading("7. Exploratory Data Analysis")

para(
    "EDA was performed to understand the distribution, trends and "
    "relationships within the mutual fund datasets."
)

chart("AUM_Growth_by_Fund_House.png")

para(
    "AUM analysis provides a view of asset growth across fund houses."
)

chart("Category_Inflow_Heatmap.png")

story.append(PageBreak())


# PAGE 9 - INVESTOR EDA

heading("8. Investor and Industry Analysis")

chart("Investor_Age_Distribution.png")

chart("State_Wise_Distribution.png")

para(
    "Investor distribution charts help examine age and geographic "
    "patterns within the available investor dataset."
)

story.append(PageBreak())


# PAGE 10 - SIP AND FOLIO

heading("9. SIP and Folio Trends")

chart("SIP_Inflow_Trend.png")

para(
    "Monthly SIP inflows reached ₹31,002 crore in December 2025 "
    "in the analysed dataset."
)

chart("Folio_Count_Growth.png")

para(
    "Industry folios increased from 13.26 crore in January 2022 "
    "to 26.12 crore in December 2025."
)

story.append(PageBreak())


# PAGE 11 - NAV

heading("10. NAV and Fund Analysis")

chart("NAV_Trend_Analysis.png")

chart("NAV_Returns_Correlation_10_Funds.png")

para(
    "NAV trends and return correlations help compare historical "
    "movement among selected schemes."
)

story.append(PageBreak())


# PAGE 12 - PERFORMANCE

heading("11. Mutual Fund Performance Analysis")

para(
    "Performance analytics include CAGR, Sharpe Ratio, Alpha, Beta, "
    "maximum drawdown and fund scorecard ranking."
)

table([
    ["Metric", "Top finding"],
    ["Top scorecard fund",
     "Mirae Asset Large Cap Fund - Regular Growth"],
    ["Overall rank", "1"],
    ["Fund score", "85.90"],
    ["3-Year CAGR", "33.99%"],
    ["Sharpe Ratio", "1.4483"]
])

para(
    "The scorecard combines multiple performance and risk-related "
    "components to rank the analysed schemes."
)

chart("Top_10_Fund_Performance.png")

story.append(PageBreak())


# PAGE 13 - CAGR AND TRACKING ERROR

heading("12. CAGR and Tracking Error")

para(
    "CAGR is used to measure annualised growth over selected periods. "
    "The highest 3-year CAGR in the comparison file was approximately "
    "35.10%, for AMFI code 119094."
)

para(
    "Tracking error measures the variability of the difference between "
    "scheme returns and benchmark returns."
)

para(
    "Five selected schemes were compared against NIFTY50 in the supplied "
    "tracking error output, with 785 observations per scheme."
)

para(
    "The lowest listed NIFTY50 tracking error was approximately 0.1884 "
    "for ICICI Pru Bluechip Fund - Direct Growth."
)

story.append(PageBreak())


# PAGE 14 - RISK

heading("13. Risk Analysis")

para(
    "Risk analysis includes Sharpe Ratio, Beta, maximum drawdown, "
    "Value at Risk and Conditional Value at Risk."
)

para(
    "The advanced analytics report identifies SBI Small Cap Fund - "
    "Direct Plan - Growth as the highest downside-risk fund in the "
    "reported comparison, with 95% VaR of -2.69%."
)

para(
    "ICICI Pru Liquid Fund - Regular Growth recorded the lowest downside "
    "risk in the report, with 95% VaR of -0.02%."
)

chart("rolling_sharpe_chart.png", height=3.8*inch)

story.append(PageBreak())


# PAGE 15 - ADVANCED ANALYTICS

heading("14. Advanced Analytics")

para(
    "Advanced analytics extends the project beyond conventional "
    "performance measures. It includes investor cohort retention, "
    "SIP continuity and sector concentration."
)

chart("investor_cohort_heatmap.png")

chart("sector_hhi_chart.png")

story.append(PageBreak())


# PAGE 16 - SIP CONTINUITY

heading("15. Investor Behaviour and SIP Continuity")

table([
    ["SIP Status", "Investors"],
    ["Active", "2,433"],
    ["At Risk", "1,116"],
    ["Discontinued", "1,213"],
    ["Total", "4,762"]
])

para(
    "The SIP continuity analysis classifies investors based on their "
    "observed SIP activity."
)

para(
    "The cohort report recorded Month 1 retention of 34.24% for the "
    "January 2024 cohort and 35.96% for the February 2024 cohort."
)

chart("sip_continuity_chart.png")

story.append(PageBreak())


# PAGE 17 - DASHBOARD

heading("16. Power BI Dashboard Overview")

para(
    "The Power BI dashboard contains five pages designed to provide "
    "interactive views of mutual fund and investor information."
)

dashboard_pages = [
    "Industry Overview",
    "Fund House and AUM Analysis",
    "Mutual Fund Performance Analysis",
    "Investor and SIP Insights",
    "NAV Detail"
]

for item in dashboard_pages:
    para("• " + item)

para(
    "The dashboard includes slicers to support interactive exploration. "
    "Dashboard screenshots were not available during preparation of this "
    "report and have therefore not been represented by substitute images."
)

story.append(PageBreak())


# PAGE 18 - FINDINGS AND RECOMMENDATIONS

heading("17. Key Findings and Recommendations")

para(
    "The analysis covers 40 schemes across 10 fund houses and provides "
    "performance, risk and investor insights."
)

para(
    "Mirae Asset Large Cap Fund - Regular Growth ranked first in the "
    "generated fund scorecard. The highest 3-year CAGR in the comparison "
    "file was approximately 35.10%."
)

para(
    "The SIP analysis identified 2,433 active, 1,116 at-risk and "
    "1,213 discontinued investors."
)

para("Recommendations:")

recommendations = [
    "Monitor fund performance alongside benchmark performance.",
    "Review downside risk before comparing schemes.",
    "Use SIP continuity insights to identify investor retention patterns.",
    "Monitor sector concentration to understand portfolio exposure.",
    "Refresh datasets and rerun validation as new data becomes available."
]

for item in recommendations:
    para("• " + item)

story.append(PageBreak())


# PAGE 19 - LIMITATIONS AND CONCLUSION

heading("18. Limitations and Conclusion")

para(
    "The findings are based on the historical datasets available for "
    "this project. Historical performance does not guarantee future returns."
)

para(
    "The monthly SIP dataset contains 12 missing values in the "
    "yoy_growth_pct field. Some schemes do not have sufficient history "
    "for every CAGR period. NAV and benchmark coverage may also differ "
    "across schemes and dates."
)

para(
    "The project demonstrates an analytical workflow covering data "
    "preparation, database design, exploratory analysis, performance "
    "measurement, risk analytics and dashboard reporting."
)

para(
    "Overall, the Mutual Fund Analytics Platform provides a structured "
    "foundation for analysing mutual fund performance and investor trends."
)

story.append(Spacer(1, 25))

para("Prepared by: Gayathri Esakki")

para(
    "GitHub: github.com/gayathriesakki/bluestock-mf-capstone"
)


# PAGE FOOTER

def footer(canvas, document):

    canvas.saveState()

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)

    canvas.drawCentredString(
        A4[0] / 2,
        25,
        f"Bluestock MF Analytics Platform | Page {document.page}"
    )

    canvas.restoreState()


# GENERATE PDF

doc.build(
    story,
    onFirstPage=footer,
    onLaterPages=footer
)

print("Final report created:", OUTPUT)
