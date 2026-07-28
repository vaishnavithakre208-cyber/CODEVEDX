# Mobile Sales Data Analysis

A Python project analyzing mobile phone sales data — cleaning the dataset, digging into sales patterns by brand and model, and visualizing the results.

## Objectives
- Analyze mobile phone sales data
- Identify the best-selling brands and models
- Understand sales trends over time
- Calculate key statistics from the dataset
- Visualize findings with charts
- Pull out insights that could inform business decisions

## Technologies Used
- Python
- Pandas – data cleaning and analysis
- Matplotlib – data visualization
- Seaborn – statistical graphs

## Project Structure
```
mobile-sales-analysis/
├── mobile_sales.csv    # dataset
├── code.py             # analysis code
├── README.md           # this file
└── graphs/             # generated charts
```

## Dataset
The dataset includes:
- Mobile brand and model name
- Price
- Units sold
- Sales amount
- Customer ratings
- Region

## What the Analysis Covers

**Data cleaning**
- Checked for missing values
- Removed irrelevant/duplicate entries
- Converted columns into the right formats for analysis

**Data analysis**
- Total sales calculations
- Top-selling brands and models
- Price vs. sales relationship

**Visualization**
- Bar chart – brand-wise sales
- Pie chart – market share by brand
- Line chart – sales trend over time

## How to Run
```bash
pip install pandas matplotlib seaborn
python code.py
```

## Sample Insights
- Identified which brands generate the highest sales
- Found the most popular models among customers
- Observed how price relates to demand

## Future Improvements
- Add a machine learning model to predict future sales
- Build an interactive dashboard with Streamlit
- Bring in real-time sales data

## Author
Vaishnavi Thakre
B.Tech Computer Engineering Student
