import plotly.express as px
import streamlit as st
import pandas as pd
import plotly.express as px
# Dashboard Title
st.set_page_config(page_title="Crypto Trading Dashboard", layout="wide")

st.title("📈 Crypto Trading Analysis Dashboard")
st.write("Fear & Greed Sentiment vs Trader Behavior")
# Load Data
trades = pd.read_csv("data/historical_data.csv")
sentiment = pd.read_csv("data/fear_greed_index.csv")
# Convert Date Columns
trades["Timestamp"] = pd.to_datetime(trades["Timestamp"], unit="ms")
trades["Date"] = trades["Timestamp"].dt.date

sentiment["date"] = pd.to_datetime(sentiment["date"]).dt.date
# Merge Datasets
merged = pd.merge(
    trades,
    sentiment,
    left_on="Date",
    right_on="date",
    how="left"
)
# KPI Section
win_rate = (merged["Closed PnL"] > 0).mean() * 100
avg_trade = merged["Size USD"].mean()
long_trades = merged["Direction"].str.contains("Long", case=False, na=False).sum()
short_trades = merged["Direction"].str.contains("Short", case=False, na=False).sum()
ratio = round(long_trades / short_trades, 2)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Trades", len(merged))
col2.metric("Win Rate", f"{win_rate:.2f}%")
col3.metric("Average Trade Size", f"${avg_trade:,.2f}")
col4.metric("Long/Short Ratio", ratio)
st.divider()
daily_pnl = merged.groupby("Date")["Closed PnL"].sum().reset_index()
fig = px.line(
    daily_pnl,
    x="Date",
    y="Closed PnL",
    title="Daily Profit & Loss"
)
st.plotly_chart(fig, width="stretch")
trade_count = merged.groupby("classification").size().reset_index(name="Trades")
fig = px.bar(
    trade_count,
    x="classification",
    y="Trades",
    title="Number of Trades by Market Sentiment"
)
st.plotly_chart(fig, width="stretch")
merged["Win"] = merged["Closed PnL"] > 0
win = (
    merged.groupby("classification")["Win"]
    .mean()
    .reset_index()
)
win["Win"] = win["Win"] * 100
fig = px.bar(
    win,
    x="classification",
    y="Win",
    title="Win Rate by Sentiment (%)"
)
st.plotly_chart(fig, width="stretch")
direction = merged["Direction"].value_counts().reset_index()
direction.columns = ["Direction", "Count"]
fig = px.pie(
    direction,
    names="Direction",
    values="Count",
    title="Trade Direction Distribution"
)
st.plotly_chart(fig, width="stretch")