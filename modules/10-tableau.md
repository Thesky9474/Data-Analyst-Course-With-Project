# Module 10: Tableau

## 🎯 Learning Objectives
- Navigate Tableau interface effectively
- Connect to various data sources
- Create interactive visualizations
- Build professional dashboards
- Share and publish your work

---

## 📚 Lesson 10.1: Getting Started with Tableau

### Tableau Products
| Product | Use Case |
|---------|----------|
| **Tableau Desktop** | Primary development tool |
| **Tableau Public** | Free version for public data |
| **Tableau Server** | Enterprise sharing platform |
| **Tableau Online** | Cloud-based sharing |

### Interface Overview
- **Data Pane** - Fields and data sources
- **Shelves** - Rows, Columns, Filters, Marks
- **Marks Card** - Color, Size, Label, Detail, Tooltip
- **Show Me Panel** - Chart type recommendations
- **Canvas** - Visualization area

---

## 📚 Lesson 10.2: Data Connections

### Supported Data Sources
- Files: Excel, CSV, JSON, PDF
- Databases: MySQL, PostgreSQL, SQL Server, Oracle
- Cloud: Google Sheets, Salesforce, Amazon Redshift
- Web Data Connectors

### Data Preparation
- Joins and Unions
- Data Interpreter
- Pivot/Unpivot
- Calculated Fields
- Data Blending

---

## 📚 Lesson 10.3: Building Visualizations

### Common Chart Types
1. **Bar Charts** - Comparing categories
2. **Line Charts** - Trends over time
3. **Scatter Plots** - Relationships between variables
4. **Maps** - Geographic data
5. **Pie/Donut Charts** - Part-to-whole relationships
6. **Treemaps** - Hierarchical data
7. **Heat Maps** - Intensity patterns

### Best Practices
- Choose appropriate chart type for your data
- Use color purposefully
- Keep visualizations clean and uncluttered
- Add context with titles and labels

---

## 📚 Lesson 10.4: Calculated Fields

```
// Basic calculations
[Sales] - [Cost]

// IF statements
IF [Sales] > 10000 THEN "High" ELSE "Low" END

// Date calculations
DATEDIFF('month', [Order Date], TODAY())

// Table calculations
RUNNING_SUM(SUM([Sales]))

// LOD expressions
{FIXED [Customer] : SUM([Sales])}
```

---

## 📚 Lesson 10.5: Dashboards & Stories

### Dashboard Components
- Multiple worksheets
- Filters and parameters
- Actions and interactivity
- Images and text
- Web pages

### Design Tips
- Create clear visual hierarchy
- Use consistent formatting
- Optimize for your audience
- Test interactivity

---

## 🎯 Project: Interactive Business Dashboard
Create a sales performance dashboard with:
- KPI cards
- Regional sales map
- Trend analysis chart
- Top products/customers
- Interactive filters

---

## ➡️ Next: Module 11 - Power BI
