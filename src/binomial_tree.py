import numpy as np 
import pandas as pd 

def price_binomial_call(spot: float, strike: float, expiration: float, rate: float, volatility: float, dividend: float, steps: int=500, american:bool = True) -> tuple[float, pd.DataFrame]:
    inputs = [spot, strike, expiration, rate, volatility, dividend]

    dt = expiration/steps 

    # up and down factor  
    up = np.exp(volatility*(np.sqrt(dt)))
    down = 1.0 / up 
    
    
    growth = np.exp((rate - dividend) * dt)
    p = (growth - down) / (up - down)
    discount_rate = np.exp(-rate * dt)

    # n is the number of movements 
    n = np.arange(steps + 1)
    # binomial for each stock price 
    stock_prices = spot * up**n *down**(steps-n)

    # option value for call 
    option_values = np.maximum(stock_prices - strike, 0.0)
    exercise_records = [] 

    # moving backwards through the tree 
    for level in range(steps -1, -1, -1):
        continuation = discount_rate* (p*option_values[1:] + (1-p)*option_values[:-1])

        if american:
            n = np.arange(level + 1)
            stock_prices = spot *up**n * down**(level - n)

            exercise = np.maximum(stock_prices - strike, 0.0)
            
            exercise_mask = (exercise > 0.0) & (exercise > continuation + 1e-8)
            if exercise_mask.any(): 
                exercise_spots = stock_prices[exercise_mask]
                advantages = exercise[exercise_mask] - continuation[exercise_mask]
                exercise_records.append({
                "step": level,
                "time_years": level * dt,
                "exercise_nodes": int(exercise_mask.sum()),
                "lowest_exercise_spot": float(exercise_spots.min()),
                "highest_exercise_spot": float(exercise_spots.max()),
                "max_exercise_advantage": float(advantages.max())
                })

            option_values = np.maximum(continuation, exercise)
        else:
            option_values = continuation

    exercise_summary = pd.DataFrame(exercise_records)
    return float(option_values[0]), exercise_summary



