
"""Generate the 12-slide Bluestock MF Analytics Platform presentation."""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "final_submission"
CHARTS = ROOT / "outputs" / "EDA_Charts"
REPORTS = ROOT / "reports"

OUTPUT_DIR.mkdir(exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(20, 35, 65)
BLUE = RGBColor(42, 100, 180)
LIGHT = RGBColor(240, 244, 250)
DARK = RGBColor(45, 50, 60)
WHITE = RGBColor(255, 255, 255)
GREEN = RGBColor(35, 130, 95)


def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT
    shape.line.fill.background()
    slide.shapes._spTree.remove(shape._element)
    slide.shapes._spTree.insert(2, shape._element)


def add_title(slide, title, number):
    box = slide.shapes.add_textbox(
        Inches(0.55), Inches(0.25), Inches(12.2), Inches(0.65)
    )
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(27)
    p.font.bold = True
    p.font.color.rgb = NAVY

    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.55), Inches(1.02), Inches(12.1), Inches(0.035)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = BLUE
    line.line.fill.background()

    footer = slide.shapes.add_textbox(
        Inches(11.7), Inches(7.08), Inches(1.0), Inches(0.2)
    )
    p = footer.text_frame.paragraphs[0]
    p.text = f"{number} / 12"
    p.font.size = Pt(9)
    p.font.color.rgb = DARK
    p.alignment = PP_ALIGN.RIGHT


def add_bullets(slide, items, x=0.8, y=1.35, w=11.8, h=5.4, size=21):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.12)
    tf.margin_right = Inches(0.12)

    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(size)
        p.font.color.rgb = DARK
        p.space_after = Pt(17)


def add_chart(slide, filename, x, y, w, h):
    paths = [
        CHARTS / filename,
        REPORTS / filename
    ]
    for path in paths:
        if path.exists():
            slide.shapes.add_picture(
                str(path), Inches(x), Inches(y),
                width=Inches(w), height=Inches(h)
            )
            return True
    return False


def add_note(slide, message, x=0.8, y=6.45, w=11.8):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(0.4)
    )
    p = box.text_frame.paragraphs[0]
    p.text = message
    p.font.size = Pt(11)
    p.font.italic = True
    p.font.color.rgb = DARK


def new_slide(title, number):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title, number)
    return slide


# Slide 1 - Title
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = NAVY

box = slide.shapes.add_textbox(
    Inches(0.9), Inches(1.55), Inches(11.5), Inches(2.2)
)
tf = box.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE

p = tf.paragraphs[0]
p.text = "MUTUAL FUND ANALYTICS PLATFORM"
p.font.size = Pt(34)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

p = tf.add_paragraph()
p.text = "Bluestock Fintech | Capstone Project"
p.font.size = Pt(23)
p.font.color.rgb = RGBColor(190, 215, 245)
p.alignment = PP_ALIGN.CENTER

p = tf.add_paragraph()
p.text = "\nData Engineering • EDA • Performance • Advanced Analytics"
p.font.size = Pt(17)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

box = slide.shapes.add_textbox(
    Inches(1), Inches(5.5), Inches(11.3), Inches(0.7)
)
p = box.text_frame.paragraphs[0]
p.text = "Presented by: Gayathri Esakki | Master's in Data Science"
p.font.size = Pt(17)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER


# Slide 2 - Problem and objectives
slide = new_slide("Problem Statement & Project Objectives", 2)
add_bullets(slide, [
    "Problem: Mutual fund information is spread across multiple datasets and sources.",
    "Build a structured analytics platform to combine and analyse mutual fund data.",
    "Create a repeatable data ingestion and database workflow.",
    "Explore trends in NAV, AUM, SIP inflows and investor activity.",
    "Evaluate fund performance using financial metrics.",
    "Generate advanced risk and investor behaviour insights."
])


# Slide 3 - Data sources
slide = new_slide("Data Sources & Technology Stack", 3)
add_bullets(slide, [
    "Data sources: AMFI India and mfapi.in.",
    "Datasets include fund master, NAV history, benchmark indices and scheme performance.",
    "Additional datasets: portfolio holdings, AUM, SIP inflows and investor transactions.",
    "Python: Pandas, NumPy, Matplotlib, Seaborn, Plotly and SciPy.",
    "Database: SQLite and SQLAlchemy.",
    "Visualisation: Power BI | Development: Jupyter Notebook, VS Code and GitHub."
], size=19)


# Slide 4 - Architecture
slide = new_slide("Project Architecture & ETL Workflow", 4)

stages = [
    ("Data Sources", "AMFI India\nmfapi.in\nCSV datasets"),
    ("ETL Process", "Ingestion\nCleaning\nTransformation"),
    ("Database", "SQLite\nStar schema\nFact & dimensions"),
    ("Analytics", "EDA\nPerformance\nAdvanced analytics"),
    ("Output", "Power BI\nReports\nInsights")
]

start_x = 0.55
for i, (heading, detail) in enumerate(stages):
    x = start_x + i * 2.55
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(2.25), Inches(2.1), Inches(2.0)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLUE

    tf = shape.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = heading
    p.font.bold = True
    p.font.size = Pt(17)
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = tf.add_paragraph()
    p.text = detail
    p.font.size = Pt(13)
    p.font.color.rgb = DARK
    p.alignment = PP_ALIGN.CENTER

    if i < 4:
        arrow = slide.shapes.add_shape(
            MSO_SHAPE.CHEVRON,
            Inches(x + 2.12), Inches(2.95),
            Inches(0.35), Inches(0.45)
        )
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = BLUE
        arrow.line.fill.background()

add_note(slide, "Workflow overview of the project data and analytics process.")


# Slide 5 - EDA highlights
slide = new_slide("EDA Highlights – AUM & Category Trends", 5)
add_chart(slide, "AUM_Growth_by_Fund_House.png", 0.65, 1.35, 5.8, 4.65)
add_chart(slide, "Category_Inflow_Heatmap.png", 6.85, 1.35, 5.8, 4.65)
add_note(slide, "Exploratory analysis was used to understand fund-house AUM and category-level inflow patterns.")


# Slide 6 - SIP and folio
slide = new_slide("EDA Highlights – SIP & Investor Trends", 6)
add_chart(slide, "SIP_Inflow_Trend.png", 0.65, 1.35, 5.8, 4.65)
add_chart(slide, "Folio_Count_Growth.png", 6.85, 1.35, 5.8, 4.65)
add_note(slide, "Monthly SIP inflows reached ₹31,002 crore in December 2025. Folio count increased over the analysed period.")


# Slide 7 - NAV analysis
slide = new_slide("EDA Highlights – NAV Analysis", 7)
add_chart(slide, "NAV_Trend_Analysis.png", 0.65, 1.35, 5.8, 4.65)
add_chart(slide, "NAV_Returns_Correlation_10_Funds.png", 6.85, 1.35, 5.8, 4.65)
add_note(slide, "NAV history was used to explore fund trends and return relationships across selected funds.")


# Slide 8 - Performance metrics
slide = new_slide("Performance Analytics", 8)
add_bullets(slide, [
    "Analysed 40 mutual fund schemes.",
    "Calculated CAGR, Sharpe Ratio, Alpha, Beta and Maximum Drawdown.",
    "Compared fund performance against benchmark indices.",
    "Mirae Asset Large Cap Fund – Regular – Growth ranked first in the fund scorecard.",
    "Its scorecard value was approximately 85.90.",
    "Highest 3-year CAGR in the comparison was approximately 35.10%."
], size=19)
add_chart(slide, "Top_10_Fund_Performance.png", 7.2, 4.1, 5.1, 2.3)


# Slide 9 - Risk metrics
slide = new_slide("Risk Analysis & Tracking Error", 9)
add_bullets(slide, [
    "Risk analysis included Value at Risk (VaR) and Conditional Value at Risk (CVaR).",
    "Rolling Sharpe Ratio was calculated using a 90-day window.",
    "Tracking error was calculated for selected funds against benchmark indices.",
    "Highest downside VaR in the report: SBI Small Cap Direct Growth (-2.69%).",
    "Lowest downside VaR in the report: ICICI Pru Liquid Regular Growth (-0.02%)."
], size=18)
add_chart(slide, "rolling_sharpe_chart.png", 7.2, 4.2, 5.0, 2.1)


# Slide 10 - Advanced analytics
slide = new_slide("Advanced Analytics & Investor Insights", 10)
add_bullets(slide, [
    "Investor cohort analysis and monthly retention tracking.",
    "SIP continuity classification: Active, At Risk and Discontinued.",
    "Sector concentration measured using the Herfindahl-Hirschman Index (HHI).",
    "SIP investors analysed: 4,762.",
    "Active: 2,433 | At Risk: 1,116 | Discontinued: 1,213.",
    "Highest sector concentration HHI: Axis Bluechip Regular Growth (2,968.28)."
], size=18)
add_chart(slide, "investor_cohort_heatmap.png", 7.2, 4.3, 5.0, 2.0)


# Slide 11 - Dashboard
slide = new_slide("Power BI Dashboard Overview", 11)
add_bullets(slide, [
    "Interactive Power BI dashboard with five pages.",
    "Industry Overview – mutual fund industry-level insights.",
    "Fund House and AUM Analysis – fund-house comparison.",
    "Mutual Fund Performance Analysis – fund performance metrics.",
    "Investor and SIP Insights – investor and SIP behaviour.",
    "NAV Detail – scheme-level NAV exploration.",
    "Dashboard pages and slicers were verified during project testing."
], size=18)
add_note(slide, "Dashboard screenshots are not embedded in this presentation; the dashboard is available in the project repository.")


# Slide 12 - Conclusion
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = NAVY

box = slide.shapes.add_textbox(
    Inches(1), Inches(0.9), Inches(11.3), Inches(1.0)
)
p = box.text_frame.paragraphs[0]
p.text = "KEY FINDINGS & CONCLUSION"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

box = slide.shapes.add_textbox(
    Inches(1.3), Inches(2.0), Inches(10.7), Inches(3.2)
)
tf = box.text_frame
tf.word_wrap = True

conclusion_items = [
    "Created a structured mutual fund analytics workflow.",
    "Combined data engineering, EDA and financial performance analysis.",
    "Generated risk, investor cohort and SIP continuity insights.",
    "Developed an interactive five-page Power BI dashboard.",
    "The platform supports data-driven mutual fund analysis."
]

for i, item in enumerate(conclusion_items):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.text = "• " + item
    p.font.size = Pt(19)
    p.font.color.rgb = WHITE
    p.space_after = Pt(15)

box = slide.shapes.add_textbox(
    Inches(1), Inches(5.7), Inches(11.3), Inches(0.8)
)
p = box.text_frame.paragraphs[0]
p.text = "THANK YOU"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = RGBColor(190, 215, 245)
p.alignment = PP_ALIGN.CENTER


# Save presentation
output_path = OUTPUT_DIR / "Bluestock_MF_Final_Presentation.pptx"
prs.save(output_path)

print("Presentation created successfully!")
print(f"Total Slides: {len(prs.slides)}")
print(f"Saved at: {output_path}")
