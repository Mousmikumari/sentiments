import pandas as pd
import matplotlib.pyplot as plt

trades = pd.read_csv("data/historical_data.csv")

print(trades.head())
print("\nShape of the dataset:")
print(trades.shape)

print("\nColumn names:")
print(trades.columns)

print("\nData types:")
print(trades.dtypes)
import pandas as pd

# Load datasets
trades = pd.read_csv("data/historical_data.csv")
sentiment = pd.read_csv("data/fear_greed_index.csv")

# First 5 rows
print("Trading Data")
print(trades.head())

print("\nFear & Greed Data")
print(sentiment.head())

# Shape
print("\nTrading Dataset Shape:", trades.shape)
print("Sentiment Dataset Shape:", sentiment.shape)

# Columns
print("\nTrading Columns:")
print(trades.columns)

print("\nSentiment Columns:")
print(sentiment.columns)

# Data Types
print("\nTrading Data Types:")
print(trades.dtypes)

print("\nSentiment Data Types:")
print(sentiment.dtypes)
print("\nMissing Values in Trading Dataset:")
print(trades.isnull().sum())

print("\nMissing Values in Sentiment Dataset:")
print(sentiment.isnull().sum())
print("\nDuplicate Rows in Trading Dataset:")
print(trades.duplicated().sum())

print("\nDuplicate Rows in Sentiment Dataset:")
print(sentiment.duplicated().sum())
# Convert Trading Timestamp to DateTime
trades["Timestamp"] = pd.to_datetime(trades["Timestamp"], unit="ms")

# Convert Sentiment Date column to DateTime
sentiment["date"] = pd.to_datetime(sentiment["date"])

print("\nTrading Timestamp:")
print(trades["Timestamp"].head())

print("\nSentiment Date:")
print(sentiment["date"].head())
# Create Date column from Timestamp
trades["Date"] = trades["Timestamp"].dt.date

# Convert sentiment date column to date only
sentiment["date"] = sentiment["date"].dt.date

print("\nTrading Date:")
print(trades["Date"].head())

print("\nSentiment Date:")
print(sentiment["date"].head())
print(trades["Date"].head())
print(trades["Date"].dtype)
print(sentiment["date"].head())
print(sentiment["date"].dtype)
merged_data = pd.merge(
    trades,
    sentiment,
    left_on="Date",
    right_on="date",
    how="left"
)
print("Merged Shape:", merged_data.shape)
print(merged_data.head())
print(sentiment.tail())
# Daily Profit and Loss
# Daily PnL per Trader (Account)
daily_pnl_account = (
    merged_data
    .groupby(["Date", "Account"])["Closed PnL"]
    .sum()
    .reset_index()
)
print(daily_pnl_account.head())
# Create a Win column
merged_data["Win"] = merged_data["Closed PnL"] > 0

# Calculate Win Rate
win_rate = merged_data["Win"].mean() * 100

print("\nOverall Win Rate:")
print(round(win_rate, 2), "%")
average_trade_size = merged_data["Size USD"].mean()
print("\nAverage Trade Size (USD):")
print(round(average_trade_size, 2))
# Number of trades per day
trades_per_day = (
    merged_data
    .groupby("Date")
    .size()
    .reset_index(name="Number of Trades")
)
print("\nTrades Per Day:")
print(trades_per_day.head())
print("\nDirection Counts:")
print(merged_data["Direction"].value_counts())
# Long vs Short Trades
long_short = merged_data[
    merged_data["Direction"].isin([
        "Open Long",
        "Close Long",
        "Open Short",
        "Close Short"
    ])
]
direction_counts = long_short["Direction"].value_counts()
print(direction_counts)
long_trades = direction_counts["Open Long"] + direction_counts["Close Long"]
short_trades = direction_counts["Open Short"] + direction_counts["Close Short"]
print("\nTotal Long Trades:", long_trades)
print("Total Short Trades:", short_trades)
print("\nLong/Short Ratio:")
print(round(long_trades / short_trades, 2))
fear_greed_pnl = (
    merged_data
    .groupby("classification")["Closed PnL"]
    .agg(["count", "sum", "mean", "median"])
    .reset_index()
)
print(fear_greed_pnl)
win_rate_sentiment = (
    merged_data
    .groupby("classification")["Win"]
    .mean()
    .reset_index()
)
win_rate_sentiment["Win"] = (
    win_rate_sentiment["Win"] * 100
)
print(win_rate_sentiment)
trade_size = (
    merged_data
    .groupby("classification")["Size USD"]
    .mean()
    .reset_index()
)
print(trade_size)
trade_frequency = (
    merged_data
    .groupby("classification")
    .size()
    .reset_index(name="Trades")
)

print(trade_frequency)
# Trades by Sentiment
trades_sentiment = merged_data.groupby("classification").size()
plt.figure(figsize=(8,5))
trades_sentiment.plot(kind="bar")
plt.title("Number of Trades by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Trades")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/trades_by_sentiment.png")
plt.show()
#win_rate
merged_data["Win"] = merged_data["Closed PnL"] > 0
win_rate = merged_data.groupby("classification")["Win"].mean() * 100
plt.figure(figsize=(8,5))
win_rate.plot(kind="bar")
plt.title("Win Rate by Market Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Win Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/win_rate_by_sentiment.png")
plt.show()
#average trade size
avg_size = merged_data.groupby("classification")["Size USD"].mean()
plt.figure(figsize=(8,5))
avg_size.plot(kind="bar")
plt.title("Average Trade Size by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Average Trade Size (USD)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/average_trade_size.png")
plt.show()
#daily PnL
daily_pnl = merged_data.groupby("Date")["Closed PnL"].sum()
plt.figure(figsize=(12,5))
daily_pnl.plot()
plt.title("Daily Profit & Loss")
plt.xlabel("Date")
plt.ylabel("Closed PnL")
plt.tight_layout()
plt.savefig("output/daily_pnl.png")
plt.show()
#long-short ratio
long_short = {
    "Long": long_trades,
    "Short": short_trades
}
plt.figure(figsize=(6,6))
plt.pie(
    long_short.values(),
    labels=long_short.keys(),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Long vs Short Trades")
plt.savefig("output/long_short_ratio.png")
plt.show()
# PnL
pnl_sentiment = merged_data.groupby("classification")["Closed PnL"].sum()
plt.figure(figsize=(8,5))
pnl_sentiment.plot(kind="bar")
plt.title("Total PnL by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Total Closed PnL")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/pnl_by_sentiment.png")
plt.show()
#trade_size
plt.figure(figsize=(8,5))
merged_data["Size USD"].hist(bins=50)
plt.title("Trade Size Distribution")
plt.xlabel("Trade Size (USD)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("output/trade_size_distribution.png")
plt.show()