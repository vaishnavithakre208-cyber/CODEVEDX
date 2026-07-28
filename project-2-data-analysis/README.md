🌦️ Exploratory Data Analysis (EDA) using Python

📌 Project Overview

This project performs Exploratory Data Analysis (EDA) on a two-week daily weather dataset containing temperature and rainfall information.

The purpose of this project is to analyze weather patterns, calculate statistical insights, identify unusual temperature values, and visualize trends using Python.

EDA helps in understanding the hidden patterns and important characteristics of a dataset before applying further analysis or machine learning techniques.

---

🎯 Objectives

- Analyze temperature and rainfall data
- Calculate descriptive statistics
- Compare weather conditions between two weeks
- Detect temperature outliers
- Visualize weather trends
- Generate meaningful conclusions from data

---

🚀 Features

1. Descriptive Statistics

The project calculates:

- Mean (Average)
- Median (Middle value)
- Standard deviation (Data spread)

for:

- Temperature
- Rainfall

These measures help understand the overall weather conditions during the two-week period.

---

2. Week-wise Comparative Analysis

The dataset is divided into:

- Week 1
- Week 2

The project compares both weeks to observe changes in:

- Average temperature
- Total rainfall
- Weather patterns

---

3. Outlier Detection

The project identifies unusually hot days using a statistical approach.

A day is considered an outlier when:

Temperature > Mean + 1.5 × Standard Deviation

This helps detect temperature values that are significantly higher than normal.

---

4. Data Visualization

The project generates visual charts:

📈 Temperature Trend Chart

- Displays daily temperature changes over the two-week period
- Helps identify temperature patterns and fluctuations

📊 Rainfall Bar Chart

- Shows rainfall recorded on each day
- Helps compare rainfall distribution throughout the dataset

---

🛠️ Technologies Used

- Python
- Pandas
- Matplotlib

---

📂 Project Structure

Weather-EDA-Project/
│
├── code.py
│
├── temperature_trend.png
│
├── rainfall_by_day.png
│
└── README.md

File Description

File| Description
code.py| Main Python program for performing EDA
temperature_trend.png| Line chart showing temperature changes
rainfall_by_day.png| Bar chart showing rainfall values
README.md| Project documentation

---

⚙️ Installation & Setup

Step 1: Install Required Libraries

Open the terminal and run:

pip install pandas matplotlib

---

Step 2: Run the Project

Execute the Python script:

python code.py

---

📊 Output

After running the program, it provides:

- Temperature statistics
- Rainfall statistics
- Week 1 vs Week 2 comparison
- List of unusually hot days
- Temperature trend visualization
- Rainfall visualization

---

📌 Example Insights

The analysis helps answer questions such as:

- What was the average temperature during the two weeks?
- Which week experienced more rainfall?
- Were there any extremely hot days?
- How did temperature change throughout the period?
- What patterns can be observed from the weather data?

---

📚 Learning Outcomes

Through this project, I learned:

- How to perform Exploratory Data Analysis using Python
- How to work with datasets using Pandas
- How to calculate statistical values
- How to compare different groups of data
- How to detect outliers using statistical techniques
- How to create visualizations using Matplotlib
- How to communicate data insights in a simple way

---

👩‍💻 Author

Vaishnavi Thakre 
B.Tech Computer Engineering Student
---

⭐ This project demonstrates the importance of analyzing and understanding data before making conclusions or predictions.
