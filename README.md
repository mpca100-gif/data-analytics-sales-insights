# Data Analytics: Retail Sales Insights

A data analytics project by **Siddharth Singh Sengar** using Python, pandas and matplotlib. It cleans a sample retail sales dataset and answers practical business questions about revenue, products, regions, categories and monthly trends.

## Business questions

1. What is the total revenue, units sold and average order value?
2. Which products earn the most revenue?
3. Which region performs best?
4. Which category drives revenue?
5. How does revenue trend month by month?

## Dataset

`data/sales.csv` contains 24 sample orders from January to June 2026 with order date, product, category, region, quantity and unit price. It is sample data created for learning, not real customer data.

## Key findings

- **Total revenue:** Rs 20,67,000 from 24 orders and 243 units; average order value is Rs 86,125.
- **Top product:** Laptop, with Rs 8,25,000 revenue, followed by Smartphone at Rs 5,20,000.
- **Top region:** North, with Rs 7,05,000 revenue; West is lowest at Rs 3,31,000.
- **Top category:** Electronics dominates with Rs 15,70,000 (about 76% of revenue), ahead of Fashion (Rs 3,01,000) and Furniture (Rs 1,96,000).
- **Monthly trend:** Revenue grows from Rs 2,40,000 in January to a peak of Rs 5,55,000 in June, suggesting strengthening demand.

## How the analysis works

`sales_analysis.py`:

1. Loads the CSV with pandas.
2. Removes duplicates and invalid rows, parses dates and numbers, and standardises region and category names.
3. Creates `revenue = quantity x unit_price` and a month column.
4. Uses `groupby` to summarise revenue by product, region, category and month.
5. Saves summary CSV files and a monthly revenue chart to `output/`.

## Run it

```bash
git clone https://github.com/mpca100-gif/data-analytics-sales-insights.git
cd data-analytics-sales-insights
pip install -r requirements.txt
python sales_analysis.py
```

## Project structure

```text
data-analytics-sales-insights/
|-- data/
|   `-- sales.csv
|-- sales_analysis.py
|-- requirements.txt
`-- README.md
```

## What I learnt

Data cleaning with pandas, `groupby` aggregation, date handling, turning raw data into business insights, and visualising trends with matplotlib.


## Output files and definitions

Running `python sales_analysis.py` creates the `output/` folder if needed and writes:

- `output/product_summary.csv` — units sold, revenue and order count grouped by product.
- `output/region_summary.csv` — units sold, revenue and order count grouped by region.
- `output/category_summary.csv` — units sold, revenue and order count grouped by category.
- `output/monthly_summary.csv` — units sold, revenue and order count grouped by month.
- `output/monthly_revenue.png` — bar chart of monthly revenue.

Definitions and cleaning rules used by the script:

- `revenue = quantity x unit_price` for each row, and `month` is the order date formatted as `YYYY-MM`.
- Duplicate rows are removed, `region` and `category` names are trimmed and title-cased, and rows are dropped when a required value is missing or unparseable, when `quantity <= 0`, or when `unit_price < 0`.
- The printed average order value is total revenue divided by the number of rows remaining after cleaning, so check that each row in `data/sales.csv` represents one order before reusing the script on another dataset.
