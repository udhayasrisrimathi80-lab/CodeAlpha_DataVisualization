# CodeAlpha_DataVisualization

Data Visualization on the Superstore Sales dataset (2015-2018) using Python, pandas, matplotlib and seaborn.
CodeAlpha Data Analytics Internship - Task 3 (Data Visualization).

## Dataset
- 9,800 orders, 18 columns (date, customer, region, state, category, product, sales)
- Date range: 03-01-2015 to 30-12-2018

## Files
- `visualization.py` - code that creates all 5 visuals
- `train.csv` - dataset
- `1_monthly_trend_by_year.png` to `5_dashboard.png` - output visuals

## Visuals and Insights

### 1. Monthly Sales Trend by Year
![Monthly Trend](1_monthly_trend_by_year.png)
Line chart with one line per year (2015-2018).
- Sales are lowest in the early months (January and February) in every year.
- Sales rise in the second half of the year, with peaks in September, November and December.
- The highest point is November 2018 (~118,000).
- 2018 is above the other years in most months.

### 2. Heatmap: Region vs Category
![Heatmap](2_region_category_heatmap.png)
Darker colour means higher sales.
- Highest cell: East - Technology (263,117), followed by West - Technology (247,405) and West - Furniture (245,348).
- Lowest cell: South - Furniture (116,531).
- Technology is the top category in Central, East, South and West.
- Furniture is strong in the West but weak in the South and Central.

### 3. Top 10 States by Sales
![Top States](3_top_states.png)
- Top state: California (~450,000).
- Top 3 states: California, New York (~310,000) and Texas (~170,000).
- California alone sells far more than any other state.
- Other top 10 states: Washington, Pennsylvania, Florida, Illinois, Michigan, Ohio, Virginia.

### 4. Top 10 Products by Sales
![Top Products](4_top_products.png)
- Best-selling product: Canon imageCLASS 2200 Advanced Copier (~61,000).
- Next: Fellowes PB500 Electric Punch Binding machine (~27,500) and Cisco TelePresence System EX90 (~22,600).
- Sales are concentrated in a few high-value items like copiers, binding machines and office chairs.

### 5. Sales Dashboard
![Dashboard](5_dashboard.png)
Four charts in one view:
- Category: Technology leads, followed by Furniture and Office Supplies.
- Region: West is highest, South is lowest.
- Yearly: sales dipped in 2016, then grew every year to 2018.
- Segment share: Consumer 50.8%, Corporate 30.4%, Home Office 18.8%.

## Conclusion
Sales grew steadily from 2016 to 2018. Technology is the top category and California is the top state. Sales peak in the last quarter of the year and are lowest in January-February. West and East lead the regions, while South has room to grow. Consumer segment gives about half of the total sales.

## Tools
Python, pandas, matplotlib, seaborn

## Note
The dataset has no profit column, so all insights are based on sales only.
