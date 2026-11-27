"""
Stock Market Analysis
---------------------
Analyzes historical stock data to find trends and patterns.
Tools: Pandas (data), NumPy (calculations), Matplotlib + Seaborn (charts), yfinance (data source).

Run:  python stock_analyzer.py
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

sns.set_style("whitegrid")

DATA_DIR = "data"
CHART_DIR = "charts"
TRADING_DAYS = 252  # assumption: ~252 trading days in a year


class StockAnalyzer:
    """Downloads stock data and performs analysis + visualization."""

    def __init__(self, tickers=None, start="2022-01-01", end="2025-12-31"):
        self.tickers = tickers or ["AAPL", "MSFT", "GOOGL", "AMZN"]
        self.start = start
        self.end = end
        self.data = {}  # ticker -> DataFrame
        os.makedirs(DATA_DIR, exist_ok=True)
        os.makedirs(CHART_DIR, exist_ok=True)

    # ------------------------------------------------------------------
    # Data loading and cleaning
    # ------------------------------------------------------------------
    def load_data(self):
        """Download data with yfinance; fall back to a saved CSV if offline."""
        for t in self.tickers:
            csv_path = os.path.join(DATA_DIR, f"{t}.csv")
            try:
                df = yf.download(t, start=self.start, end=self.end,
                                 auto_adjust=True, progress=False)
                if isinstance(df.columns, pd.MultiIndex):
                    df.columns = df.columns.droplevel(1)
                if df.empty:
                    raise ValueError("no data returned")
                df.to_csv(csv_path)
                print(f"[OK] Downloaded {t} ({len(df)} rows)")
            except Exception as e:
                if os.path.exists(csv_path):
                    df = pd.read_csv(csv_path, index_col=0, parse_dates=True)
                    print(f"[WARN] {t}: download failed ({e}); using saved CSV")
                else:
                    print(f"[ERROR] {t}: could not load data ({e})")
                    continue
            self.data[t] = self._clean(df)
        return bool(self.data)

    @staticmethod
    def _clean(df):
        """Sort by date, drop duplicates, fill small gaps, add indicators."""
        df = df.sort_index()
        df = df[~df.index.duplicated(keep="first")]
        df = df.ffill().dropna()
        # Indicators
        df["MA20"] = df["Close"].rolling(20).mean()
        df["MA50"] = df["Close"].rolling(50).mean()
        df["Daily Return"] = df["Close"].pct_change()
        df["Cumulative Return"] = (1 + df["Daily Return"]).cumprod() - 1
        df["Volatility"] = df["Daily Return"].rolling(30).std() * np.sqrt(TRADING_DAYS)
        std20 = df["Close"].rolling(20).std()
        df["BB Upper"] = df["MA20"] + 2 * std20
        df["BB Lower"] = df["MA20"] - 2 * std20
        return df

    def _check(self):
        if not self.data:
            print("No data loaded. Choose option 1 first.")
            return False
        return True

    def _save(self, name):
        path = os.path.join(CHART_DIR, name)
        plt.tight_layout()
        plt.savefig(path, dpi=120)
        print(f"Saved: {path}")
        plt.show()

    # ------------------------------------------------------------------
    # Numeric analysis
    # ------------------------------------------------------------------
    def summary(self):
        """Key statistics for each stock."""
        if not self._check():
            return
        rows = []
        for t, df in self.data.items():
            r = df["Daily Return"].dropna()
            rows.append({
                "Ticker": t,
                "Start Price": round(df["Close"].iloc[0], 2),
                "End Price": round(df["Close"].iloc[-1], 2),
                "Total Return %": round(df["Cumulative Return"].iloc[-1] * 100, 2),
                "Avg Daily Return %": round(r.mean() * 100, 3),
                "Annual Volatility %": round(r.std() * np.sqrt(TRADING_DAYS) * 100, 2),
                "Highest Close": round(df["Close"].max(), 2),
                "Lowest Close": round(df["Close"].min(), 2),
                "Avg Volume": int(df["Volume"].mean()),
            })
        table = pd.DataFrame(rows).set_index("Ticker")
        print("\n=== SUMMARY STATISTICS ===")
        print(table.to_string())
        table.to_csv(os.path.join(DATA_DIR, "summary.csv"))
        best = table["Total Return %"].idxmax()
        risky = table["Annual Volatility %"].idxmax()
        print(f"\nBest performer: {best} | Most volatile (riskiest): {risky}")

    def trend_signal(self):
        """Simple trend check: is price above its 50-day moving average?"""
        if not self._check():
            return
        print("\n=== TREND SIGNAL (Close vs 50-day MA) ===")
        for t, df in self.data.items():
            last = df.iloc[-1]
            trend = "UPTREND" if last["Close"] > last["MA50"] else "DOWNTREND"
            print(f"{t}: Close {last['Close']:.2f} vs MA50 {last['MA50']:.2f} -> {trend}")

    # ------------------------------------------------------------------
    # Visualizations
    # ------------------------------------------------------------------
    def plot_prices(self):
        if not self._check():
            return
        plt.figure(figsize=(11, 6))
        for t, df in self.data.items():
            plt.plot(df.index, df["Close"], label=t)
        plt.title("Closing Price Over Time")
        plt.xlabel("Date"); plt.ylabel("Price (USD)"); plt.legend()
        self._save("1_closing_prices.png")

    def plot_moving_averages(self, ticker):
        if not self._check() or ticker not in self.data:
            print("Ticker not loaded.")
            return
        df = self.data[ticker]
        plt.figure(figsize=(11, 6))
        plt.plot(df.index, df["Close"], label="Close", alpha=0.6)
        plt.plot(df.index, df["MA20"], label="20-day MA")
        plt.plot(df.index, df["MA50"], label="50-day MA")
        plt.title(f"{ticker}: Price with Moving Averages")
        plt.xlabel("Date"); plt.ylabel("Price (USD)"); plt.legend()
        self._save(f"2_moving_avg_{ticker}.png")

    def plot_returns_distribution(self):
        if not self._check():
            return
        plt.figure(figsize=(11, 6))
        for t, df in self.data.items():
            sns.kdeplot(df["Daily Return"].dropna() * 100, label=t, fill=True, alpha=0.2)
        plt.title("Distribution of Daily Returns")
        plt.xlabel("Daily Return (%)"); plt.legend()
        self._save("3_returns_distribution.png")

    def plot_cumulative_returns(self):
        if not self._check():
            return
        plt.figure(figsize=(11, 6))
        for t, df in self.data.items():
            plt.plot(df.index, df["Cumulative Return"] * 100, label=t)
        plt.title("Cumulative Return Since Start")
        plt.xlabel("Date"); plt.ylabel("Return (%)"); plt.legend()
        self._save("4_cumulative_returns.png")

    def plot_volatility(self):
        if not self._check():
            return
        plt.figure(figsize=(11, 6))
        for t, df in self.data.items():
            plt.plot(df.index, df["Volatility"] * 100, label=t)
        plt.title("Rolling 30-Day Annualized Volatility")
        plt.xlabel("Date"); plt.ylabel("Volatility (%)"); plt.legend()
        self._save("5_volatility.png")

    def plot_volume(self, ticker):
        if not self._check() or ticker not in self.data:
            print("Ticker not loaded.")
            return
        df = self.data[ticker]
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True,
                                       gridspec_kw={"height_ratios": [2, 1]})
        ax1.plot(df.index, df["Close"], color="tab:blue")
        ax1.set_ylabel("Price (USD)")
        ax1.set_title(f"{ticker}: Price and Trading Volume")
        ax2.bar(df.index, df["Volume"], color="tab:gray")
        ax2.set_ylabel("Volume"); ax2.set_xlabel("Date")
        self._save(f"6_volume_{ticker}.png")

    def plot_correlation(self):
        if not self._check():
            return
        if len(self.data) < 2:
            print("Need at least 2 stocks for correlation.")
            return
        returns = pd.DataFrame({t: df["Daily Return"] for t, df in self.data.items()}).dropna()
        plt.figure(figsize=(7, 6))
        sns.heatmap(returns.corr(), annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f")
        plt.title("Correlation of Daily Returns")
        self._save("7_correlation_heatmap.png")

    def plot_bollinger(self, ticker):
        if not self._check() or ticker not in self.data:
            print("Ticker not loaded.")
            return
        df = self.data[ticker]
        plt.figure(figsize=(11, 6))
        plt.plot(df.index, df["Close"], label="Close")
        plt.plot(df.index, df["MA20"], label="20-day MA", linestyle="--")
        plt.fill_between(df.index, df["BB Lower"], df["BB Upper"], alpha=0.2, label="Bollinger Band")
        plt.title(f"{ticker}: Bollinger Bands")
        plt.xlabel("Date"); plt.ylabel("Price (USD)"); plt.legend()
        self._save(f"8_bollinger_{ticker}.png")

    def run_all(self):
        """Generate every analysis and chart for the first ticker / all tickers."""
        if not self._check():
            return
        first = list(self.data.keys())[0]
        self.summary()
        self.trend_signal()
        self.plot_prices()
        self.plot_moving_averages(first)
        self.plot_returns_distribution()
        self.plot_cumulative_returns()
        self.plot_volatility()
        self.plot_volume(first)
        self.plot_correlation()
        self.plot_bollinger(first)


# ----------------------------------------------------------------------
# Menu UI
# ----------------------------------------------------------------------
def pick_ticker(analyzer):
    options = list(analyzer.data.keys())
    t = input(f"Enter ticker {options}: ").strip().upper()
    return t


def main():
    analyzer = StockAnalyzer()
    menu = """
========= STOCK MARKET ANALYSIS =========
1. Load / download data
2. Summary statistics
3. Trend signal (price vs 50-day MA)
4. Plot closing prices
5. Plot moving averages
6. Plot daily returns distribution
7. Plot cumulative returns
8. Plot volatility
9. Plot price + volume
10. Plot correlation heatmap
11. Plot Bollinger bands
12. Run full analysis (all of the above)
13. Change stocks / date range
0. Exit
=========================================
"""
    while True:
        print(menu)
        choice = input("Enter choice: ").strip()
        if choice == "1":
            analyzer.load_data()
        elif choice == "2":
            analyzer.summary()
        elif choice == "3":
            analyzer.trend_signal()
        elif choice == "4":
            analyzer.plot_prices()
        elif choice == "5":
            analyzer.plot_moving_averages(pick_ticker(analyzer))
        elif choice == "6":
            analyzer.plot_returns_distribution()
        elif choice == "7":
            analyzer.plot_cumulative_returns()
        elif choice == "8":
            analyzer.plot_volatility()
        elif choice == "9":
            analyzer.plot_volume(pick_ticker(analyzer))
        elif choice == "10":
            analyzer.plot_correlation()
        elif choice == "11":
            analyzer.plot_bollinger(pick_ticker(analyzer))
        elif choice == "12":
            analyzer.run_all()
        elif choice == "13":
            raw = input("Tickers separated by commas (e.g. AAPL,TSLA,TCS.NS): ")
            tickers = [x.strip().upper() for x in raw.split(",") if x.strip()]
            start = input("Start date (YYYY-MM-DD): ").strip() or analyzer.start
            end = input("End date (YYYY-MM-DD): ").strip() or analyzer.end
            if tickers:
                analyzer = StockAnalyzer(tickers, start, end)
                analyzer.load_data()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()