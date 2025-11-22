def recommend_diabetes_friendly_diet(nutrient_totals):
    # Placeholder: Replace with real logic or ML model
    recommendations = []
    if nutrient_totals.get('sugar', 0) > 30:
        recommendations.append('Reduce sugar intake. Choose low-GI foods.')
    if nutrient_totals.get('carbs', 0) > 200:
        recommendations.append('Limit carbohydrate intake. Prefer whole grains.')
    if nutrient_totals.get('fiber', 0) < 25:
        recommendations.append('Increase fiber intake with vegetables and legumes.')
    if not recommendations:
        recommendations.append('Your diet is diabetes-friendly today!')
    return recommendations
