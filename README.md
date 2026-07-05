# Crypto Trading Behavior Analysis using Fear & Greed Index
Project Overview
This project analyzes cryptocurrency traders' behavior under different market sentiment conditions using the Fear & Greed Index.
The objective is to understand whether trader performance and trading behavior change during periods of Fear, Greed, Neutral, and Extreme Greed.

The project includes:

- Data Cleaning
- Data Preparation
- Exploratory Data Analysis
- Performance Analysis
- Interactive Streamlit Dashboard
Dataset
Trading Dataset
 Contains:
- Account
- Coin
- Execution Price
- Trade Size
- Direction
- Closed PnL
- Timestamp

Total Records:211224
2. Fear & Greed Dataset

Contains:
- Date
- Sentiment Value
- Classification

Total Records:2,644
Technologies Used
- Python
- Pandas
- Plotly
- Streamlit

Project Workflow
1. Load datasets
2. Check missing values
3. Check duplicates
4. Convert timestamps
5. Merge datasets
6. Calculate KPIs
7. Perform sentiment analysis
8. Build interactive dashboard

KPIs Calculated
- Daily Profit & Loss
- Win Rate
- Average Trade Size
- Trades per Day
- Long/Short Ratio

---
Dashboard
To Run:
bash
streamlit run dashboard.py
Run the analysis
bash
python app.py

Visualizations

The project generates the following charts:

- Trades by Market Sentiment
- Win Rate by Sentiment
- Average Trade Size by Sentiment
- Daily Profit & Loss
- Long vs Short Ratio
- Total PnL by Sentiment
- Trade Size Distribution

All charts are stored inside the output folder.

Insights

- Traders achieved the highest average PnL during Greed periods.
- Win rate increased during Extreme Greed.
- Fear periods had the highest trading activity.
- Average trade size was significantly larger during Fear.

Strategy Recommendations

1. Reduce leverage during Fear periods to minimize risk.
2. Increase trade size cautiously during Greed only when historical win rate remains favorable.

Result
The project successfully demonstrates how cryptocurrency trader behavior changes under different market sentiment conditions by combining historical trading data with the Fear & Greed Index. The findings provide practical insights that can support better risk management and trading strategies.

