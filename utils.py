import yfinance as yf
import pandas as pd

def fetch_stock_data(ticker, start_date, end_date):
    """
    Fetches stock data from Yahoo Finance.
    """
    df = yf.download(ticker, start=start_date, end=end_date)
    return df

def calculate_indicators(df):
    """
    Calculates technical indicators for the stock data.
    Currently adds SMA_50.
    """
    if df.empty:
        return df

    # Create a copy to avoid SettingWithCopyWarning if applicable
    df = df.copy()

    # Media Móvil de 50 días (Tendencia a corto plazo)
    df['SMA_50'] = df['Close'].rolling(window=50).mean()

    return df
