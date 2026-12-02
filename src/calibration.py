from datetime import date
import datetime as dt
import numpy as np 
import pandas as pd

from pathlib import Path

from binomial_tree import price_binomial_call
from exploratory_analysis import load_prices


ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = ROOT_DIR / "data" / "raw"

def build_model_inputs(
    prices: pd.DataFrame,
    rates: pd.DataFrame,
    dividends: pd.DataFrame,
    valuation_date: str,
    strike: float,
    expiration: str,
    volatility_window: int = 252,
    steps: int = 500,
    bill_days: int = 91
) -> dict[str, float | int]:

    valuation = date.fromisoformat(valuation_date)

    prices = prices.copy() 
    rates = rates.copy() 
    dividends = dividends.copy() 

    for frame in [prices, rates, dividends]:
        frame["Date"] = pd.to_datetime(frame["Date"], utc=True).dt.date

    # we only desire prices before expiery to prevent look-ahead 
    prices = (prices.loc[prices["Date"] <= valuation].sort_values("Date"))

    spot = float(prices.iloc[-1]["Close"])
    adjusted_close = prices["Adj Close"] 

    log_returns = np.log(adjusted_close / adjusted_close(1)).dropna() 

    volatility = float(log_returns.tail(volatility_window).std(ddof=1) * np.sqrt(252)) 
    discount = float(rates.iloc[-1]["Close"]) / 100

    t_bill_price = 1.0 - dividends*bill_days/360 

    rate = float(-np.log(bill_price_fraction) / (bill_days / 365))

    window_start = valuation - pd.Timedelta(days=365)

    # between valid dates, add all dividends together 
    trailing_dividends = dividends.loc[(dividends["Date"] > window_start) & (dividends["Date"] <= valuation), "Dividends"].sum()

    dividend_yield = float(trailing_dividends / spot)
    maturity = (expiry - valuation).days / 365

    return {
        "spot": spot,
        "strike": float(strike),
        "maturity": maturity,
        "rate": rate,
        "volatility": volatility,
        "dividend_yield": dividend_yield,
        "steps": steps
    }

