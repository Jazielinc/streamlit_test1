# streamlit_test1
A Financial Dashboard using yfinance and streamlit to test the libraries and the AI.

## Features
- **Stock Analysis**: Visualize stock data including candlestick charts and moving averages.
- **Indicators**: Automatically calculates the 50-day Simple Moving Average (SMA).
- **Interactive**: Built with Streamlit for a responsive user interface.

## Project Structure
- `app.py`: The main Streamlit application entry point.
- `utils.py`: Contains utility functions for data fetching and calculation of indicators.
- `tests/`: Contains unit tests for the utility functions.

## Running the Application
To run the dashboard locally:
```bash
streamlit run app.py
```

## Running Tests
This project uses `pytest` for unit testing. To run the tests:
```bash
pytest
```
