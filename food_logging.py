import pandas as pd
from datetime import datetime

def log_food_entry(food_name, quantity, nutrients_dict, log_file='data/food_log.csv'):
    entry = {
        'date': datetime.now().strftime('%Y-%m-%d'),
        'food': food_name,
        'quantity': quantity,
        **nutrients_dict
    }
    try:
        df = pd.read_csv(log_file)
        df = pd.concat([df, pd.DataFrame([entry])], ignore_index=True)
    except FileNotFoundError:
        df = pd.DataFrame([entry])
    df.to_csv(log_file, index=False)
    return entry
