# Module 11: Power BI

## 🎯 Learning Objectives
- Navigate Power BI Desktop
- Build data models and relationships
- Create DAX measures
- Design interactive reports
- Publish and share dashboards

---

## 📚 Lesson 11.1: Power BI Overview

### Power BI Components
| Component | Description |
|-----------|-------------|
| **Power BI Desktop** | Free authoring tool |
| **Power BI Service** | Cloud-based sharing |
| **Power BI Mobile** | Mobile app access |
| **Power BI Report Server** | On-premises publishing |

### Interface Layout
- **Report View** - Design visualizations
- **Table View** - View data tables
- **Model View** - Create relationships
- **Fields Pane** - Data fields
- **Visualizations Pane** - Chart options
- **Filters Pane** - Apply filters

---

## 📚 Lesson 11.2: Data Modeling

### Relationships
- One-to-Many (most common)
- Many-to-Many
- Cross-filter direction
- Active vs Inactive relationships

### Star Schema
- Fact tables (transactions)
- Dimension tables (descriptive)
- Optimized for BI queries

---

## 📚 Lesson 11.3: DAX Fundamentals

```dax
// Measures
Total Sales = SUM(Sales[Amount])

Revenue = SUMX(Sales, Sales[Quantity] * Sales[Price])

Profit Margin = DIVIDE([Profit], [Revenue], 0)

// Time Intelligence
YTD Sales = TOTALYTD([Total Sales], Calendar[Date])

Previous Month = CALCULATE([Total Sales], PREVIOUSMONTH(Calendar[Date]))

MoM Growth = ([Total Sales] - [Previous Month]) / [Previous Month]

// Filtering
High Value Sales = CALCULATE([Total Sales], Sales[Amount] > 1000)

// Counting
Customer Count = DISTINCTCOUNT(Sales[CustomerID])
```

---

## 📚 Lesson 11.4: Visualizations

### Common Visuals
- Card, KPI, Gauge
- Bar/Column charts
- Line and Area charts
- Pie/Donut charts
- Tables and Matrices
- Maps (Filled, Bubble)
- Slicers

### Formatting Tips
- Consistent color theme
- Clear titles and labels
- Appropriate data labels
- Custom tooltips

---

## 📚 Lesson 11.5: Publishing & Sharing

### Workspaces
- Personal workspace
- Shared workspaces
- Access management

### Features
- Scheduled refresh
- Row-level security
- Dashboards and reports
- Subscriptions and alerts

---

## 🎯 Project: Executive Summary Report
Build complete sales analytics report:
- Revenue KPIs
- Sales trends
- Geographic breakdown
- Product performance
- Customer analytics

---

## ➡️ Next: Module 12 - Storytelling with Data
