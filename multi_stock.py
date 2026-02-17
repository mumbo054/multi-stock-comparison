import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


def get_stock_data(symbols):
    data = yf.download(symbols, period="6mo")["Close"]
    return data


def normalize_prices(df):
    normalized = df / df.iloc[0] * 100
    return normalized


def plot_comparison(df):
    plt.figure()
    
    for column in df.columns:
        plt.plot(df.index, df[column], label=column)

    plt.title("Multi-Stock Comparison (Normalized)")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price (Base=100)")
    plt.legend()
    plt.show()


def main():
    user_input = input(
        "Enter stock symbols separated by comma (example RELIANCE.NS,TCS.NS,INFY.NS): "
    )
    
    symbols = [s.strip().upper() for s in user_input.split(",")]

    df = get_stock_data(symbols)

    if df.empty:
        print("No data found.")
        return

    normalized_df = normalize_prices(df)

    plot_comparison(normalized_df)


if __name__ == "__main__":
    main()
