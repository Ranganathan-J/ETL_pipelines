import yfinance as yf

class StockDataExtractor:
    def __init__(self, ticker):
        self.ticker = ticker

    def fetch_data(self, period='1mo', interval='1d'):
        """
        Fetch historical stock data for the given ticker.

        :param period: The period over which to fetch data (e.g., '1mo', '3mo', '1y').
        :param interval: The data interval (e.g., '1d', '1h', '5m').
        :return: A DataFrame containing the historical stock data.
        """
        stock = yf.Ticker(self.ticker)
        data = stock.history(period=period, interval=interval)
        return data