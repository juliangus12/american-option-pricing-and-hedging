import matplotlib.pyplot as plt 
import numpy as np 
import pandas as pd 
from pathlib import Path 

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = ROOT_DIR / "data" / "raw"

def load_prices(filepath: Path) -> pd.DataFrame: 
    if not filepath.is_file():
        raise FileNotFoundError(f"No prices file found at {filepath}!")

    prices = pd.read_csv(filepath)

    if prices.empty: 
        raise ValueError(f"Loaded prices file: {filepath} is empty!")

    prices["Date"] = pd.to_datetime(prices["Date"], utc=True)
    
    
    # must be in sorted date-order, no duplicates, and no negaive/0/NaN values 
    prices = (prices.drop_duplicates().sort_values(by="Date").reset_index(drop=True))

    return prices 

if __name__ == "__main__":
    filepath = RAW_DATA_DIR / "historical_prices" / "SPY.csv"

    prices = load_prices(filepath)

    print(prices.head())
    print(f"{prices.describe()}")
