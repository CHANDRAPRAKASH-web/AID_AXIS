

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.food_logging import log_food_entry
from app.nutrient_analysis import analyze_nutrients
from app.diet_recommendation import recommend_diabetes_friendly_diet


# Sidebar navigation
st.sidebar.title('NutriTrack Navigation')
page = st.sidebar.radio('Go to', ['Food Log', 'Progress', 'Recommendations', 'Profile'])

# Food database for suggestions
food_db = [
    'apple', 'banana', 'rice', 'chicken breast', 'broccoli', 'egg', 'eggs'
]

def get_nutrients_for_food(food_name, quantity):
    db = {
        'apple': {'calories': 52, 'sugar': 10, 'carbs': 14, 'protein': 0.3, 'fiber': 2.4},
        'banana': {'calories': 89, 'sugar': 12, 'carbs': 23, 'protein': 1.1, 'fiber': 2.6},
        'rice': {'calories': 130, 'sugar': 0.1, 'carbs': 28, 'protein': 2.7, 'fiber': 0.4},
        'chicken breast': {'calories': 165, 'sugar': 0, 'carbs': 0, 'protein': 31, 'fiber': 0},
        'broccoli': {'calories': 34, 'sugar': 1.7, 'carbs': 7, 'protein': 2.8, 'fiber': 2.6},
        'egg': {'calories': 155, 'sugar': 1.1, 'carbs': 1.1, 'protein': 13, 'fiber': 0},
        'eggs': {'calories': 155, 'sugar': 1.1, 'carbs': 1.1, 'protein': 13, 'fiber': 0},
    }
    base = db.get(food_name.lower())
    if base:
        factor = quantity / 100
        return {k: round(v * factor, 2) for k, v in base.items()}
    else:
        return {'calories': 0, 'sugar': 0, 'carbs': 0, 'protein': 0, 'fiber': 0}

if page == 'Food Log':
    st.title('Nutrient Tracker & Diabetes Diet Recommender')
    st.header('Log Your Food')
    food = st.selectbox('Food Name', options=food_db, index=0)
    quantity = st.number_input('Quantity (g)', min_value=1, value=100)
    if st.button('Log Food'):
        nutrients = get_nutrients_for_food(food, quantity)
        entry = log_food_entry(food, quantity, nutrients)
        st.success(f'Logged: {entry}')

if page == 'Progress':
    st.title('Progress & Visualizations')
    log_file = 'data/food_log.csv'
    if os.path.exists(log_file):
        daily = analyze_nutrients(log_file)
        st.dataframe(daily)
        st.line_chart(daily[['calories', 'sugar', 'carbs', 'protein', 'fiber']])
        st.header('Progress Comparison')
        st.bar_chart(daily[['sugar', 'carbs', 'protein']])
    else:
        st.info('No food log found. Start logging your food!')

if page == 'Recommendations':
    st.title('Diet Recommendation for Diabetes')
    log_file = 'data/food_log.csv'
    if os.path.exists(log_file):
        daily = analyze_nutrients(log_file)
        today = pd.Timestamp.today().strftime('%Y-%m-%d')
        if today in daily.index:
            recs = recommend_diabetes_friendly_diet(daily.loc[today].to_dict())
            for rec in recs:
                st.info(rec)
        else:
            st.info('Log today\'s food to get recommendations.')
    else:
        st.info('No food log found. Start logging your food!')

if page == 'Profile':
    st.title('Profile & Settings')
    st.info('Profile features coming soon! Set your goals and preferences here.')

# Data Visualization
st.header('Daily Nutrient Intake')
log_file = 'data/food_log.csv'
if os.path.exists(log_file):
    daily = analyze_nutrients(log_file)
    st.dataframe(daily)
    st.line_chart(daily[['calories', 'sugar', 'carbs', 'protein', 'fiber']])
    # Progress Comparison
    st.header('Progress Comparison')
    st.bar_chart(daily[['sugar', 'carbs', 'protein']])
    # Diet Recommendation
    st.header('Diet Recommendation for Diabetes')
    today = pd.Timestamp.today().strftime('%Y-%m-%d')
    if today in daily.index:
        recs = recommend_diabetes_friendly_diet(daily.loc[today].to_dict())
        for rec in recs:
            st.info(rec)
    else:
        st.info('Log today\'s food to get recommendations.')
else:
    st.info('No food log found. Start logging your food!')
