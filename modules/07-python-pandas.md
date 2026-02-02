# Module 7: Python for Data Analysis - Pandas

## 🎯 Learning Objectives
- Create and manipulate DataFrames and Series
- Import/export data from CSV, Excel, JSON, SQL
- Clean and transform messy data
- Merge, join, and concatenate datasets
- Perform GroupBy operations
- Work with time series data

---

## 📚 Core Concepts

### DataFrames & Series
```python
import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'salary': [50000, 65000, 55000]
})

# Series operations
print(df['salary'].mean())  # Average salary
```

### Data Import/Export
```python
# Read/Write CSV
df = pd.read_csv('sales.csv')
df.to_csv('output.csv', index=False)

# Read/Write Excel
df = pd.read_excel('report.xlsx', sheet_name='Data')
df.to_excel('output.xlsx', index=False)
```

### Data Selection
```python
# Column selection
df['name']                    # Single column
df[['name', 'salary']]        # Multiple columns

# Row selection
df.loc[0]                     # By label
df.iloc[0:5]                  # By position

# Conditional
df[df['salary'] > 50000]
df.query('age > 25 and salary > 50000')
```

### Data Cleaning
```python
# Handle missing values
df.dropna()
df.fillna(0)
df.fillna(df.mean())

# Remove duplicates
df.drop_duplicates()

# Type conversion
df['date'] = pd.to_datetime(df['date'])
```

### Merging & Joining
```python
# Merge (SQL-style)
merged = pd.merge(orders, customers, on='customer_id', how='left')

# Concatenate
combined = pd.concat([df1, df2], ignore_index=True)
```

### GroupBy Operations
```python
# Aggregate by group
df.groupby('department')['salary'].mean()

# Multiple aggregations
df.groupby('department').agg({
    'salary': ['mean', 'sum'],
    'name': 'count'
})
```

### Time Series
```python
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
monthly_sales = df.resample('M')['sales'].sum()
df['ma_7day'] = df['sales'].rolling(window=7).mean()
```

---

## 🎯 Project: E-commerce Sales Analysis
- Clean and prepare data
- Calculate revenue by category
- Identify top customers
- Analyze monthly trends
- Export summary report

---

## ➡️ Next: Module 8 - Data Visualization with Python
