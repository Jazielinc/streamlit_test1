import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
from utils import fetch_stock_data, calculate_indicators

def test_fetch_stock_data():
    # Mock yfinance.download
    with patch('utils.yf.download') as mock_download:
        # Create a dummy DataFrame
        data = {
            'Open': [10, 11, 12],
            'High': [12, 13, 14],
            'Low': [9, 10, 11],
            'Close': [11, 12, 13],
            'Volume': [100, 110, 120]
        }
        mock_df = pd.DataFrame(data)
        mock_download.return_value = mock_df

        ticker = "TEST"
        start = "2023-01-01"
        end = "2023-01-10"

        df = fetch_stock_data(ticker, start, end)

        # Check if yf.download was called with correct arguments
        mock_download.assert_called_once_with(ticker, start=start, end=end)

        # Check if the returned DataFrame is the one we mocked
        pd.testing.assert_frame_equal(df, mock_df)

def test_calculate_indicators():
    # Create a dummy DataFrame
    data = {'Close': [float(i) for i in range(100)]} # Need enough data for 50-day SMA
    df = pd.DataFrame(data)

    result_df = calculate_indicators(df)

    # Check if SMA_50 column exists
    assert 'SMA_50' in result_df.columns

    # Check first 49 values are NaN (since window is 50)
    assert pd.isna(result_df['SMA_50'].iloc[48])

    # Check 50th value (index 49) has a value
    assert not pd.isna(result_df['SMA_50'].iloc[49])

    # Check calculation for a simple case
    # Mean of 0 to 49 is 24.5
    expected_mean = sum(range(50)) / 50
    assert result_df['SMA_50'].iloc[49] == expected_mean

def test_calculate_indicators_empty():
    df = pd.DataFrame()
    result_df = calculate_indicators(df)
    assert result_df.empty
