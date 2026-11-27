# Multi-Stock Comparison

A lightweight Python script that fetches 6-month historical closing prices for multiple stocks using `yfinance`, normalizes them to a base of 100, and plots a side-by-side performance comparison chart with `matplotlib`.

## Features

- Fetches 6 months (`6mo`) of daily closing prices for any comma-separated list of ticker symbols
- Normalizes all prices to a starting value of **100** (`df / df.iloc[0] * 100`) so stocks with different share prices can be compared on percentage performance
- Plots all selected stocks on a single interactive `matplotlib` chart

## Prerequisites

- Python 3.8+
- Dependencies:
  - `yfinance`
  - `pandas`
  - `matplotlib`

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/mumbo054/multi-stock-comparison.git
   cd multi-stock-comparison
   ```

2. Install the required packages:
   ```bash
   pip install yfinance pandas matplotlib
   ```

## Usage

Run the script:
```bash
python multi_stock.py
```

When prompted, enter comma-separated stock ticker symbols (for example, NSE tickers with `.NS` or US tickers like `AAPL,MSFT,GOOGL`):
```text
Enter stock symbols separated by comma (example RELIANCE.NS,TCS.NS,INFY.NS): RELIANCE.NS,TCS.NS,INFY.NS
```

A `matplotlib` window will open displaying the normalized price comparison over the last 6 months.

## Project Structure

```text
multi-stock-comparison/
├── multi_stock.py      # Main script to fetch, normalize, and plot stock data
├── requirements.txt    # Dependencies file
└── README.md           # Project documentation
```
