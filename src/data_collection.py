
'''
FE 620 - Pricing and Hedging 
Author Julian Gutierrez 
Script to gather:
    1. Historical equity prices
    2. Dividend distributions 
    3. Risk-free rates
    4. Option chains 

'''

import yfinance as yf 
import pandas as pd 
import pathlib 
import datetime 

CURR_DIR = Path(__file__).resolve() 
ROOT_DIR = CURR_DIR.parent().parent()
DATA_DIR = ROOT_DIR / "data" / "raw" 


def get_prices(tickr: str, start:str, end:str, interval: str = "1d") -> pd.DataFrame: 
    pass

def get_dividends(ticker: str, start: str, end: str) -> pd.DataFrame:
    pass 


# ^IRX	13-week Treasury bill yield
def get_t_rates(start: str, end: str, ticker: str = "^IRX"): 
    pass

def get_option_expirations(ticker: str) -> tuple[str, ...]:
    pass

def save_data(data: pd.DataFrame, directory: Path, filename: str) -> None: 
    pass 

def main() -> None:
    pass 
