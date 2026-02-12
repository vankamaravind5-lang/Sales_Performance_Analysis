# 📊 Sales Performance Analysis Project

## 📌 Project Overview

This project analyzes sales data to evaluate business performance,
identify revenue trends, measure profitability, and generate actionable
insights.

The project includes: - Data Cleaning - Exploratory Data Analysis
(EDA) - KPI Calculation - Interactive Streamlit Dashboard

------------------------------------------------------------------------

## 📂 Project Structure

Sales_Performance_Analysis/ │ ├── data/ │ ├── sales_2000_members.csv │
└── cleaned_sales_data.csv │ ├── src/ │ ├── data_cleaning.py │ ├──
analysis.py │ └── visualization.py │ ├── dashboard/ │ └── app.py │ ├──
requirements.txt └── README.md

------------------------------------------------------------------------

## 🛠 Tools & Technologies Used

-   Python
-   Pandas
-   Matplotlib
-   Streamlit
-   NumPy
-   VS Code

------------------------------------------------------------------------

## 📊 Key Features

### 1️⃣ Data Cleaning

-   Removed duplicate records
-   Checked missing values
-   Converted Order Date to datetime format
-   Calculated Profit Margin %

### 2️⃣ Sales Analysis

-   Total Sales Calculation
-   Top 5 Products by Sales
-   Top 5 Products by Profit
-   Monthly Sales Trend
-   Region-wise Sales Analysis
-   Category-wise Sales Analysis
-   Average Profit Margin

### 3️⃣ Interactive Dashboard

Built using Streamlit with: - KPI metrics display - Region filter -
Monthly sales trend visualization - Category-wise performance view

------------------------------------------------------------------------

## 📈 Business Insights

-   Identified highest revenue generating product
-   Identified most profitable product
-   Found best performing region
-   Observed monthly sales trends
-   Compared category performance
-   Evaluated overall business profit margin

------------------------------------------------------------------------

## 🚀 How to Run the Project

### Step 1: Install Requirements

pip install -r requirements.txt

If requirements.txt is not available:

pip install pandas matplotlib streamlit

------------------------------------------------------------------------

### Step 2: Run the Dashboard

Navigate to project folder:

streamlit run dashboard/app.py

Then open in browser:

http://localhost:8501

------------------------------------------------------------------------

## 🔮 Future Enhancements

-   Sales Forecasting (Time Series Analysis)
-   Customer Segmentation (RFM Analysis)
-   Machine Learning Model for Profit Prediction
-   Power BI Dashboard Version
-   Deployment on Streamlit Cloud

------------------------------------------------------------------------

## 👨‍💻 Author

Vanka\
Sales Performance Analysis Project\
Built using Python & Streamlit
