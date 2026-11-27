#       Project10

<img width="400" height="400" alt="HungryRiceCookerGIFbyRiceRobot" src="https://github.com/user-attachments/assets/a5b38a42-c247-4f1b-b192-e91607ae7f1d" />

<img width="1425" height="445" alt="image" src="https://github.com/user-attachments/assets/93ddfbd0-b3eb-438e-b81f-7edd0917c681" />


## Stock Market Analysis 📈

>> A Python project that analyzes historical stock market data to identify trends and patterns in stock prices, and visualizes performance against indicators such as moving averages and trading volume.

## Features 🪶

>> Downloads historical data using yfinance (saved as CSV in data/)
>> Data cleaning (sorting, duplicate removal, filling gaps)
>> Indicators: 20/50-day moving averages, daily and cumulative returns, rolling volatility, Bollinger Bands
>> Summary statistics and a simple trend signal for each stock
>> 8 visualizations saved to charts/
>> Menu-driven, class-based (OOP) program


## Tools and Libraries 🏘️

Library	        |        Used for
Pandas	        | Data loading, cleaning, rolling calculations
NumPy           | Volatility, annualization (np.sqrt)
Matplotlib      |	Line, bar and band charts
Seaborn         |	Heatmap, distribution plots, styling
yfinance        |	Downloading Yahoo Finance data

## Dataset📊

Yahoo Finance historical stock prices, accessed through the yfinance library. Default stocks: AAPL, MSFT, GOOGL, AMZN. Default period: 2022-01-01 to 2025-12-31. Both can be changed from menu option 13 (Indian stocks work too, e.g. TCS.NS, RELIANCE.NS).
.📈
<img width="480" height="360" alt="MarketCrashCryptoGIFbyPERFECTL00P" src="https://github.com/user-attachments/assets/646434ab-7ec2-4162-a0ee-aaf15815f903" />

## Installation and Usage ⭐

pip install -r requirements.txt
python stock_analyzer.py

Choose 1 to load data, then any analysis option, or 12 to run everything.

## Project Structure ⭐

stock-market-analysis/
├── stock_analyzer.py
├── requirements.txt        
├── README.md
├── data/      (downloaded CSV files and summary.csv)
└── charts/    (saved PNG charts)

<img width="1425" height="353" alt="image" src="https://github.com/user-attachments/assets/927a829e-5846-4d53-aa37-742f32cc74fd" />


## Charts Generated 📈

1} Closing prices over time
2} Price with 20/50-day moving averages
3} Distribution of daily returns
4} Cumulative returns
5} Rolling 30-day volatility
6} Price with trading volume
7} Correlation heatmap of returns
8} Bollinger Bands

<img width="480" height="269" alt="AnimationDataGIFbyTheExplainerStudio" src="https://github.com/user-attachments/assets/432021bc-dd0b-485d-8c25-329f2a7e7dc9" />

## Assumptions 🤔🤔

>> Adjusted closing prices are used (splits and dividends accounted for).
>> A year has 252 trading days, used to annualize volatility.
>> Missing values are forward-filled (a non-trading gap keeps the last known price).
>> Volatility is the standard deviation of daily returns over a 30-day window.
>> Bollinger Bands use a 20-day average +/- 2 standard deviations.
>> The analysis is historical only; it does not predict future prices and is not financial advice.
>> If the download fails (no internet), previously saved CSV files in data/ are used.

## Key Terms (quick reference) ⭐

>> Moving Average: average price over the last N days; smooths out noise. Price above it suggests an uptrend.
>> Daily Return: percentage change in price from the previous day.
>> Volatility: how much returns fluctuate; higher means riskier.
>> Volume: number of shares traded in a day.
>> Correlation: how closely two stocks move together (-1 to +1).
>> Bollinger Bands: a band of 2 standard deviations around the moving average; touching an edge shows an unusually high or low price.

## Conclusions 🪶

Add your findings here after running the project, for example: which stock gave the highest return, which was the most volatile, and which stocks are most correlated.

## Author 🪶

Tejani Janvi . COMPUTER SCIENCE AND ENGINEERING STUDENT 

WITH LOTS OF HARD WORK AND PASSION >>>>>>>

GIVE STARSSS ✨✨✨✨✨✨
<img width="480" height="480" alt="SuperStarGIFbyMicrosoftEducation" src="https://github.com/user-attachments/assets/bbdbe7b0-c0d3-468b-b92f-6aa72a8ee92c" />



