# Bitcoin Market Sentiment & Trader Performance Analysis


## Project Overview

This project analyzes the relationship between Bitcoin market sentiment and trader performance.

The objective is to understand how market emotions such as Fear and Greed impact trading behaviour, profitability, risk, and decision-making.


## Dataset

Two datasets were used:

### 1. Bitcoin Fear & Greed Index

Features:
- Date
- Sentiment Value
- Market Classification (Fear/Greed)


### 2. Historical Trader Data

Features:
- Trader Account
- Asset
- Buy/Sell Direction
- Trade Size
- Execution Time
- Fees
- Closed Profit & Loss


## Project Workflow

1. Data Loading
2. Data Cleaning
3. Date Formatting
4. Dataset Merging
5. Feature Engineering
6. Exploratory Data Analysis
7. Trader Behaviour Analysis
8. Machine Learning Prediction


## Feature Engineering

Created new features:

- Trade Result (Profit/Loss)
- Net Profit after fees
- ROI Percentage
- Trade Size Category
- Sentiment Encoding


## Analysis Performed

### Sentiment Impact

Analyzed:
- Profitability during Fear market
- Profitability during Greed market
- Trading behaviour changes


### Trader Behaviour

Studied:

- Buy/Sell patterns
- Position behaviour
- Risk exposure


### Top Trader Analysis

Identified highest performing traders based on net profitability.


## Machine Learning Model

Built a Random Forest Classification model.

Goal:

Predict whether a trade will be profitable.

Input Features:

- Market Sentiment
- Trade Amount
- Trading Fee
- Trade Side
- Position Type


## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Machine Learning


## Results

The analysis discovered relationships between market psychology and trader performance.

The ML model successfully learned trading patterns and predicted profitable trade behaviour.


## Author

Harish C

AI & Generative AI Engineer

Portfolio:
https://hrishx.vercel.app/