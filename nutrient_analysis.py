import pandas as pd

def analyze_nutrients(log_file='data/food_log.csv'):
    df = pd.read_csv(log_file)
    daily = df.groupby('date').sum(numeric_only=True)
    return daily
