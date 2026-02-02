"""
PowerPoint Generator for Data Analyst Course Modules
Creates professional presentations with consistent branding
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# Color scheme - Professional Blue theme
COLORS = {
    'primary': RGBColor(0, 82, 147),      # Deep Blue
    'secondary': RGBColor(0, 168, 225),   # Light Blue
    'accent': RGBColor(255, 140, 0),      # Orange
    'text': RGBColor(51, 51, 51),         # Dark Gray
    'white': RGBColor(255, 255, 255),
    'light_bg': RGBColor(240, 248, 255),  # Alice Blue
}

def create_title_slide(prs, title, subtitle):
    """Create a title slide with gradient-like design"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Background shape
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(7.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['primary']
    shape.line.fill.background()
    
    # Accent bar
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(3.2), Inches(13.33), Inches(0.1))
    accent.fill.solid()
    accent.fill.fore_color.rgb = COLORS['accent']
    accent.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(12), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(12), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = COLORS['secondary']
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def create_section_slide(prs, title):
    """Create a section divider slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Left accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.3), Inches(7.5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = COLORS['primary']
    bar.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.8), Inches(11), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    
    return slide

def create_content_slide(prs, title, bullet_points):
    """Create a content slide with bullet points"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header bar
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = COLORS['primary']
    header.line.fill.background()
    
    # Title on header
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.6), Inches(12), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, point in enumerate(bullet_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(22)
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(12)
    
    return slide

def create_two_column_slide(prs, title, left_items, right_items, left_title="", right_title=""):
    """Create a two-column slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = COLORS['primary']
    header.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    
    # Left column title
    if left_title:
        lt = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(5.5), Inches(0.5))
        p = lt.text_frame.paragraphs[0]
        p.text = left_title
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = COLORS['secondary']
    
    # Left column
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.9), Inches(5.5), Inches(5))
    tf = left_box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(left_items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(8)
    
    # Right column title
    if right_title:
        rt = slide.shapes.add_textbox(Inches(7), Inches(1.4), Inches(5.5), Inches(0.5))
        p = rt.text_frame.paragraphs[0]
        p.text = right_title
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = COLORS['secondary']
    
    # Right column
    right_box = slide.shapes.add_textbox(Inches(7), Inches(1.9), Inches(5.5), Inches(5))
    tf = right_box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(right_items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(8)
    
    return slide

def create_closing_slide(prs, next_module):
    """Create a closing slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLORS['primary']
    bg.line.fill.background()
    
    # Thank you text
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Thank You!"
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    
    # Next module
    next_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(12), Inches(1))
    tf = next_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"Next: {next_module}"
    p.font.size = Pt(24)
    p.font.color.rgb = COLORS['secondary']
    p.alignment = PP_ALIGN.CENTER
    
    return slide

# ============ MODULE GENERATORS ============

def generate_module_01():
    """Module 1: Introduction to Data Analytics"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    create_title_slide(prs, "Module 1: Introduction to Data Analytics", 
                       "Understanding the Fundamentals of Data Analysis")
    
    create_section_slide(prs, "📊 What is Data Analytics?")
    
    create_content_slide(prs, "Data Analytics Definition", [
        "Process of examining, cleaning, transforming, and modeling data",
        "Discovering useful information and patterns",
        "Supporting decision-making with data-driven insights",
        "Converting raw data into actionable business intelligence"
    ])
    
    create_content_slide(prs, "Why Data Analytics Matters", [
        "Companies using data-driven decisions are 23% more profitable",
        "Competitive advantage through trend identification",
        "Operational efficiency and cost reduction",
        "Better customer understanding leads to improved products"
    ])
    
    create_section_slide(prs, "📈 Types of Analytics")
    
    create_two_column_slide(prs, "Four Types of Analytics",
        ["DESCRIPTIVE: What happened?", "DIAGNOSTIC: Why did it happen?"],
        ["PREDICTIVE: What will happen?", "PRESCRIPTIVE: What should we do?"],
        "Looking Back", "Looking Forward")
    
    create_content_slide(prs, "Descriptive Analytics", [
        "Summarizes historical data to understand past performance",
        "Examples: Monthly sales reports, KPI dashboards",
        "Tools: Excel, SQL, Tableau, Power BI",
        "Foundation for all other analytics types"
    ])
    
    create_content_slide(prs, "Diagnostic Analytics", [
        "Examines data to understand causes of outcomes",
        "Techniques: Drill-down, correlation, root cause analysis",
        "Examples: Why did sales drop? What caused churn?",
        "Answers the 'Why' behind the 'What'"
    ])
    
    create_content_slide(prs, "Predictive Analytics", [
        "Uses historical data to forecast future outcomes",
        "Techniques: Statistical modeling, machine learning",
        "Examples: Sales forecasting, risk assessment",
        "Helps organizations prepare for what's coming"
    ])
    
    create_content_slide(prs, "Prescriptive Analytics", [
        "Recommends actions based on analysis",
        "Techniques: Optimization, simulation, A/B testing",
        "Examples: Optimal pricing, resource allocation",
        "Most advanced form - tells you what to do"
    ])
    
    create_section_slide(prs, "👨‍💻 The Data Analyst Role")
    
    create_two_column_slide(prs, "Key Responsibilities",
        ["Data collection from various sources", "Data cleaning and preparation", 
         "Statistical analysis and exploration", "Creating visualizations"],
        ["Building dashboards and reports", "Communicating insights to stakeholders",
         "Collaborating with cross-functional teams", "Identifying trends and patterns"],
        "Technical Work", "Communication")
    
    create_two_column_slide(prs, "Essential Skills",
        ["SQL & Database Management", "Excel/Spreadsheets (Advanced)", 
         "Python or R Programming", "Tableau / Power BI"],
        ["Critical Thinking", "Communication & Storytelling",
         "Problem Solving", "Business Acumen"],
        "Technical Skills", "Soft Skills")
    
    create_section_slide(prs, "🏭 Industry Applications")
    
    create_content_slide(prs, "Data Analytics Across Industries", [
        "Finance: Fraud detection, risk assessment, trading insights",
        "Healthcare: Patient outcomes, resource optimization",
        "Retail: Customer segmentation, inventory management",
        "Marketing: Campaign performance, customer journey",
        "Manufacturing: Quality control, predictive maintenance"
    ])
    
    create_section_slide(prs, "⚖️ Data Ethics & Privacy")
    
    create_content_slide(prs, "Ethical Principles", [
        "Privacy: Collect only necessary data, protect personal info",
        "Transparency: Be clear about data usage and methods",
        "Fairness: Avoid bias, ensure representative data",
        "Key regulations: GDPR (EU), CCPA (CA), HIPAA (Healthcare)"
    ])
    
    create_closing_slide(prs, "Module 2: Excel Mastery for Analysts")
    
    return prs

def generate_module_02():
    """Module 2: Excel Mastery"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    create_title_slide(prs, "Module 2: Excel Mastery for Analysts",
                       "Master the Foundation Tool Every Data Analyst Needs")
    
    create_section_slide(prs, "📊 Advanced Excel Functions")
    
    create_content_slide(prs, "Lookup Functions", [
        "VLOOKUP: Vertical lookup from left to right",
        "XLOOKUP: Modern replacement, works in any direction",
        "INDEX-MATCH: Most flexible combination",
        "HLOOKUP: Horizontal lookup for row-based data"
    ])
    
    create_content_slide(prs, "Conditional Functions", [
        "SUMIF / SUMIFS: Sum based on conditions",
        "COUNTIF / COUNTIFS: Count meeting criteria",
        "AVERAGEIF / AVERAGEIFS: Average with conditions",
        "IF / IFS / SWITCH: Conditional logic"
    ])
    
    create_content_slide(prs, "Text & Date Functions", [
        "CONCAT, LEFT, RIGHT, MID: Text manipulation",
        "TRIM, CLEAN: Data cleaning",
        "YEAR, MONTH, DAY, WEEKDAY: Date extraction",
        "DATEDIF, EDATE, EOMONTH: Date calculations"
    ])
    
    create_section_slide(prs, "📈 Pivot Tables")
    
    create_content_slide(prs, "Pivot Table Essentials", [
        "Summarize thousands of rows in seconds",
        "Drag-and-drop interface for ease of use",
        "Group data by categories, dates, numbers",
        "Add calculated fields for custom metrics"
    ])
    
    create_content_slide(prs, "Pivot Table Features", [
        "Slicers: Visual filtering buttons",
        "Timelines: Filter by date ranges",
        "Pivot Charts: Visualizations from pivot data",
        "Multiple data sources: Combine data with relationships"
    ])
    
    create_section_slide(prs, "🔄 Power Query")
    
    create_content_slide(prs, "Power Query Benefits", [
        "Connect to multiple data sources (files, databases, web)",
        "Transform and clean data with visual interface",
        "Combine (merge/append) multiple tables",
        "Automate recurring data preparation tasks"
    ])
    
    create_content_slide(prs, "Common Transformations", [
        "Remove duplicates and errors",
        "Split and merge columns",
        "Pivot/Unpivot data",
        "Change data types automatically"
    ])
    
    create_section_slide(prs, "📊 Dashboard Creation")
    
    create_content_slide(prs, "Dashboard Best Practices", [
        "Plan layout before building",
        "Use consistent colors and fonts",
        "Include KPI summary cards at top",
        "Add interactive elements (slicers, dropdowns)"
    ])
    
    create_content_slide(prs, "Dashboard Elements", [
        "Charts: Bar, Line, Pie, Combo",
        "Conditional Formatting: Data bars, icons, color scales",
        "Sparklines: Mini charts in cells",
        "Form controls: Dropdowns, checkboxes, scroll bars"
    ])
    
    create_section_slide(prs, "🎯 Module Project")
    
    create_content_slide(prs, "Project: Sales Performance Dashboard", [
        "Import and clean sales data with Power Query",
        "Create Pivot Tables for key metrics",
        "Build interactive charts and visualizations",
        "Add slicers and conditional formatting",
        "Create executive summary with KPIs"
    ])
    
    create_closing_slide(prs, "Module 3: Statistics for Data Analysis")
    
    return prs

def generate_module_04():
    """Module 4: SQL Fundamentals"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    create_title_slide(prs, "Module 4: SQL Fundamentals",
                       "Query Databases Like a Pro")
    
    create_section_slide(prs, "🗄️ Database Basics")
    
    create_content_slide(prs, "What is SQL?", [
        "Structured Query Language for database management",
        "Standard language for relational databases",
        "Used to query, insert, update, and delete data",
        "Essential skill for every data analyst"
    ])
    
    create_two_column_slide(prs, "Key Database Concepts",
        ["Table: Collection of rows and columns", "Row (Record): Single data entry",
         "Column (Field): Specific attribute", "Primary Key: Unique identifier"],
        ["Foreign Key: Links between tables", "Schema: Database structure",
         "Query: Request for data", "Index: Speed up searches"],
        "Structure", "Relationships")
    
    create_section_slide(prs, "📝 Basic Queries")
    
    create_content_slide(prs, "SELECT Statement", [
        "SELECT * FROM table - Get all columns",
        "SELECT col1, col2 FROM table - Specific columns",
        "SELECT DISTINCT col FROM table - Unique values",
        "SELECT col AS 'Alias' - Rename columns"
    ])
    
    create_content_slide(prs, "WHERE Clause - Filtering", [
        "WHERE col = 'value' - Exact match",
        "WHERE col > 100 - Comparison operators",
        "WHERE col IN ('a', 'b') - Multiple values",
        "WHERE col LIKE '%pattern%' - Pattern matching",
        "WHERE col IS NULL / IS NOT NULL - Null handling"
    ])
    
    create_content_slide(prs, "ORDER BY & LIMIT", [
        "ORDER BY col ASC - Ascending order",
        "ORDER BY col DESC - Descending order",
        "ORDER BY col1, col2 - Multiple columns",
        "LIMIT 10 - Restrict results",
        "LIMIT 10 OFFSET 20 - Pagination"
    ])
    
    create_section_slide(prs, "📊 Aggregate Functions")
    
    create_content_slide(prs, "Common Aggregations", [
        "COUNT(*) - Count all rows",
        "SUM(col) - Sum values",
        "AVG(col) - Calculate average",
        "MIN(col) / MAX(col) - Find extremes"
    ])
    
    create_content_slide(prs, "GROUP BY & HAVING", [
        "GROUP BY col - Aggregate by groups",
        "GROUP BY col1, col2 - Multiple grouping",
        "HAVING COUNT(*) > 5 - Filter groups",
        "HAVING vs WHERE - Filter before vs after grouping"
    ])
    
    create_section_slide(prs, "🔗 JOINs")
    
    create_content_slide(prs, "Types of JOINs", [
        "INNER JOIN - Only matching rows",
        "LEFT JOIN - All left + matching right",
        "RIGHT JOIN - All right + matching left",
        "FULL OUTER JOIN - All rows from both"
    ])
    
    create_content_slide(prs, "JOIN Syntax", [
        "SELECT cols FROM table1",
        "INNER JOIN table2 ON table1.id = table2.id",
        "Multiple JOINs can be chained",
        "Use aliases for cleaner code: FROM customers c"
    ])
    
    create_section_slide(prs, "🔍 Advanced Queries")
    
    create_content_slide(prs, "Subqueries", [
        "Nested SELECT within another query",
        "Can be used in WHERE, FROM, SELECT",
        "Example: WHERE id IN (SELECT id FROM ...)",
        "Useful for complex filtering logic"
    ])
    
    create_content_slide(prs, "Common Table Expressions (CTEs)", [
        "WITH cte_name AS (SELECT ...)",
        "Makes complex queries readable",
        "Can reference CTE multiple times",
        "Better than nested subqueries"
    ])
    
    create_content_slide(prs, "Window Functions", [
        "ROW_NUMBER() - Sequential numbering",
        "RANK() / DENSE_RANK() - Ranking with ties",
        "SUM() OVER() - Running totals",
        "LAG() / LEAD() - Previous/Next row values"
    ])
    
    create_section_slide(prs, "🎯 Module Project")
    
    create_content_slide(prs, "Project: E-commerce Database Analysis", [
        "Write queries to analyze customer orders",
        "Calculate revenue by product category",
        "Find top customers using aggregations",
        "Use JOINs to combine customer and order data",
        "Create monthly sales trend analysis"
    ])
    
    create_closing_slide(prs, "Module 5: Advanced SQL")
    
    return prs

def generate_module_07():
    """Module 7: Python Pandas"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    create_title_slide(prs, "Module 7: Python for Data Analysis",
                       "Master Pandas for Data Manipulation")
    
    create_section_slide(prs, "🐼 Pandas Fundamentals")
    
    create_content_slide(prs, "What is Pandas?", [
        "Python library for data manipulation and analysis",
        "Built on top of NumPy for performance",
        "Two main data structures: Series and DataFrame",
        "Industry standard for data analysis in Python"
    ])
    
    create_content_slide(prs, "DataFrames & Series", [
        "Series: 1D labeled array (like a column)",
        "DataFrame: 2D labeled data (like a table)",
        "Index: Labels for rows",
        "Columns: Named fields with consistent types"
    ])
    
    create_section_slide(prs, "📥 Data Import/Export")
    
    create_two_column_slide(prs, "Reading & Writing Data",
        ["pd.read_csv('file.csv')", "pd.read_excel('file.xlsx')",
         "pd.read_json('file.json')", "pd.read_sql(query, conn)"],
        ["df.to_csv('output.csv')", "df.to_excel('output.xlsx')",
         "df.to_json('output.json')", "df.to_sql('table', conn)"],
        "Reading Data", "Writing Data")
    
    create_section_slide(prs, "🔍 Data Selection")
    
    create_content_slide(prs, "Selecting Data", [
        "df['column'] - Single column (Series)",
        "df[['col1', 'col2']] - Multiple columns (DataFrame)",
        "df.loc[row, col] - Label-based selection",
        "df.iloc[row, col] - Position-based selection"
    ])
    
    create_content_slide(prs, "Conditional Filtering", [
        "df[df['col'] > 100] - Filter by condition",
        "df[(cond1) & (cond2)] - Multiple conditions (AND)",
        "df[(cond1) | (cond2)] - Multiple conditions (OR)",
        "df.query('col > 100') - Query string syntax"
    ])
    
    create_section_slide(prs, "🧹 Data Cleaning")
    
    create_content_slide(prs, "Handling Missing Data", [
        "df.isnull().sum() - Count missing values",
        "df.dropna() - Remove rows with missing",
        "df.fillna(value) - Fill missing with value",
        "df.fillna(method='ffill') - Forward fill"
    ])
    
    create_content_slide(prs, "Data Transformation", [
        "df.astype(type) - Convert data types",
        "df['col'].str.upper() - String operations",
        "df.drop_duplicates() - Remove duplicates",
        "df.rename(columns={'old': 'new'}) - Rename columns"
    ])
    
    create_section_slide(prs, "🔗 Merging & Joining")
    
    create_content_slide(prs, "Combining DataFrames", [
        "pd.concat([df1, df2]) - Stack vertically",
        "pd.merge(df1, df2, on='key') - SQL-style join",
        "merge(..., how='left/right/inner/outer')",
        "df1.join(df2) - Join on index"
    ])
    
    create_section_slide(prs, "📊 GroupBy Operations")
    
    create_content_slide(prs, "Aggregating Data", [
        "df.groupby('col').mean() - Group and aggregate",
        "df.groupby(['a', 'b']).sum() - Multiple groups",
        "df.groupby('col').agg({'x': 'sum', 'y': 'mean'})",
        "df.groupby('col').transform('sum') - Same shape"
    ])
    
    create_section_slide(prs, "📅 Time Series")
    
    create_content_slide(prs, "Working with Dates", [
        "pd.to_datetime(col) - Convert to datetime",
        "df['date'].dt.year/month/day - Extract components",
        "df.resample('M').sum() - Aggregate by period",
        "df.rolling(window=7).mean() - Moving average"
    ])
    
    create_section_slide(prs, "🎯 Module Project")
    
    create_content_slide(prs, "Project: Sales Data Analysis", [
        "Load and explore e-commerce dataset",
        "Clean missing values and fix data types",
        "Calculate key metrics with GroupBy",
        "Analyze trends over time",
        "Export summary report to Excel"
    ])
    
    create_closing_slide(prs, "Module 8: Data Visualization with Python")
    
    return prs

def generate_module_10():
    """Module 10: Tableau"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    create_title_slide(prs, "Module 10: Tableau",
                       "Create Stunning Interactive Visualizations")
    
    create_section_slide(prs, "🎨 Tableau Overview")
    
    create_content_slide(prs, "Tableau Products", [
        "Tableau Desktop: Primary development tool",
        "Tableau Public: Free version for public data",
        "Tableau Server: Enterprise sharing platform",
        "Tableau Online: Cloud-based solution"
    ])
    
    create_content_slide(prs, "Interface Components", [
        "Data Pane: Fields and data sources",
        "Shelves: Rows, Columns, Filters, Marks",
        "Marks Card: Color, Size, Label, Tooltip",
        "Show Me Panel: Chart recommendations",
        "Canvas: Your visualization workspace"
    ])
    
    create_section_slide(prs, "🔌 Data Connections")
    
    create_two_column_slide(prs, "Supported Data Sources",
        ["Excel and CSV files", "SQL Databases (MySQL, PostgreSQL)",
         "Cloud services (Salesforce, Google)", "JSON and PDF files"],
        ["Live connection: Real-time data", "Extract: Faster performance",
         "Joins and Unions", "Data blending"],
        "File Types", "Connection Types")
    
    create_section_slide(prs, "📊 Building Visualizations")
    
    create_content_slide(prs, "Common Chart Types", [
        "Bar Charts: Compare categories",
        "Line Charts: Show trends over time",
        "Scatter Plots: Relationships between variables",
        "Maps: Geographic data visualization",
        "Treemaps & Heat Maps: Hierarchical/intensity data"
    ])
    
    create_content_slide(prs, "Best Practices", [
        "Choose appropriate chart for your data",
        "Use color purposefully and consistently",
        "Keep visualizations clean and uncluttered",
        "Add context with titles, labels, tooltips"
    ])
    
    create_section_slide(prs, "🧮 Calculated Fields")
    
    create_content_slide(prs, "Creating Calculations", [
        "Basic math: [Sales] - [Cost]",
        "IF statements: IF [Sales] > 1000 THEN 'High' END",
        "Date functions: DATEDIFF, DATEPART",
        "String functions: CONTAINS, LEFT, RIGHT"
    ])
    
    create_content_slide(prs, "Advanced Calculations", [
        "Table Calculations: RUNNING_SUM, RANK",
        "LOD Expressions: {FIXED [Dim] : SUM([Measure])}",
        "Parameters: User-controlled inputs",
        "Sets: Dynamic groupings of data"
    ])
    
    create_section_slide(prs, "📊 Dashboards")
    
    create_content_slide(prs, "Dashboard Components", [
        "Multiple worksheets combined",
        "Filters and parameters for interactivity",
        "Actions: Filter, Highlight, URL, Navigate",
        "Layout containers for organization"
    ])
    
    create_content_slide(prs, "Dashboard Design Tips", [
        "Plan layout before building",
        "Create clear visual hierarchy",
        "Most important info at top-left",
        "Use consistent formatting throughout",
        "Test interactivity thoroughly"
    ])
    
    create_section_slide(prs, "🎯 Module Project")
    
    create_content_slide(prs, "Project: Interactive Business Dashboard", [
        "Connect to sales data source",
        "Create KPI summary cards",
        "Build regional sales map",
        "Add trend analysis line chart",
        "Create top products/customers views",
        "Combine into interactive dashboard"
    ])
    
    create_closing_slide(prs, "Module 11: Power BI")
    
    return prs

def generate_module_11():
    """Module 11: Power BI"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    create_title_slide(prs, "Module 11: Power BI",
                       "Microsoft's Business Intelligence Platform")
    
    create_section_slide(prs, "🔷 Power BI Overview")
    
    create_content_slide(prs, "Power BI Components", [
        "Power BI Desktop: Free authoring tool",
        "Power BI Service: Cloud sharing (Pro license)",
        "Power BI Mobile: Access on any device",
        "Power BI Report Server: On-premises solution"
    ])
    
    create_content_slide(prs, "Interface Layout", [
        "Report View: Design your visualizations",
        "Table View: See and edit your data",
        "Model View: Create relationships",
        "Fields/Visualizations/Filters panes"
    ])
    
    create_section_slide(prs, "🔗 Data Modeling")
    
    create_content_slide(prs, "Building the Data Model", [
        "Import data from multiple sources",
        "Create relationships between tables",
        "Star schema: Fact and Dimension tables",
        "Manage relationships in Model View"
    ])
    
    create_content_slide(prs, "Relationship Types", [
        "One-to-Many: Most common (e.g., Customer → Orders)",
        "Many-to-Many: Complex relationships",
        "Cross-filter direction: Single or Both",
        "Active vs Inactive relationships"
    ])
    
    create_section_slide(prs, "📐 DAX Fundamentals")
    
    create_content_slide(prs, "Basic DAX Measures", [
        "Total Sales = SUM(Sales[Amount])",
        "Order Count = COUNT(Orders[OrderID])",
        "Avg Price = AVERAGE(Products[Price])",
        "Customer Count = DISTINCTCOUNT(Sales[CustomerID])"
    ])
    
    create_content_slide(prs, "DAX Functions", [
        "CALCULATE: Change filter context",
        "FILTER: Create filtered tables",
        "DIVIDE: Safe division (handles errors)",
        "ALL: Remove filters"
    ])
    
    create_content_slide(prs, "Time Intelligence", [
        "TOTALYTD: Year-to-date totals",
        "SAMEPERIODLASTYEAR: Compare to last year",
        "PREVIOUSMONTH: Previous period values",
        "DATEADD: Date calculations"
    ])
    
    create_section_slide(prs, "📊 Visualizations")
    
    create_two_column_slide(prs, "Common Visuals",
        ["Cards & KPIs", "Bar/Column charts", "Line & Area charts",
         "Pie/Donut charts"],
        ["Tables & Matrices", "Maps (Filled, Bubble)", "Slicers",
         "Custom visuals from marketplace"],
        "Basic", "Advanced")
    
    create_content_slide(prs, "Formatting Best Practices", [
        "Use consistent color theme",
        "Clear titles and labels",
        "Appropriate data labels",
        "Custom tooltips for context",
        "Mobile-optimized layouts"
    ])
    
    create_section_slide(prs, "🌐 Publishing & Sharing")
    
    create_content_slide(prs, "Power BI Service", [
        "Publish from Desktop to Service",
        "Create workspaces for team collaboration",
        "Schedule data refresh",
        "Set up alerts and subscriptions",
        "Row-level security for data protection"
    ])
    
    create_section_slide(prs, "🎯 Module Project")
    
    create_content_slide(prs, "Project: Executive Summary Report", [
        "Import and model sales data",
        "Create DAX measures for KPIs",
        "Build revenue and trend visualizations",
        "Add geographic analysis",
        "Design interactive executive dashboard",
        "Publish and share to Power BI Service"
    ])
    
    create_closing_slide(prs, "Module 12: Storytelling with Data")
    
    return prs

# ============ MAIN EXECUTION ============

def main():
    """Generate all module presentations"""
    output_dir = "ppts"
    os.makedirs(output_dir, exist_ok=True)
    
    modules = [
        ('01_Introduction_to_Data_Analytics', generate_module_01),
        ('02_Excel_Mastery', generate_module_02),
        ('04_SQL_Fundamentals', generate_module_04),
        ('07_Python_Pandas', generate_module_07),
        ('10_Tableau', generate_module_10),
        ('11_Power_BI', generate_module_11),
    ]
    
    print("=" * 50)
    print("  Data Analyst Course - PPT Generator")
    print("=" * 50)
    
    for name, generator in modules:
        print(f"\n[*] Generating: {name}.pptx")
        try:
            prs = generator()
            filepath = os.path.join(output_dir, f"{name}.pptx")
            prs.save(filepath)
            print(f"    [OK] Saved to {filepath}")
        except Exception as e:
            print(f"    [ERROR] {e}")
    
    print("\n" + "=" * 50)
    print("  All presentations generated successfully!")
    print("=" * 50)

if __name__ == "__main__":
    main()
