"""
Unit 2 - Problem 8: Predict Air Quality Index
Level 4: Advanced
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_air_quality_data
from utils.regression_utils import calculate_metrics, print_metrics, plot_feature_importance, plot_residuals

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 8: PREDICT AIR QUALITY INDEX")
    print("="*80 + "\n")
    
    df = generate_air_quality_data(n_samples=500)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/air_quality.csv', index=False)
    print("✓ Data saved\n")
    
    print(df.head())
    print(f"\nCorrelation matrix:\n{df.corr()['AQI'].sort_values(ascending=False)}")
    
    X = df[['NO2', 'SO2', 'PM25', 'Temperature', 'Humidity']].values
    y = df['AQI'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    metrics = calculate_metrics(y_test, y_pred)
    
    print_metrics(metrics)
    
    # Regression coefficients
    print("\n" + "="*80)
    print("REGRESSION COEFFICIENTS")
    print("="*80)
    
    features = ['NO2', 'SO2', 'PM25', 'Temperature', 'Humidity']
    coef_df = pd.DataFrame({
        'Feature': features,
        'Coefficient': model.coef_,
        'Abs_Coefficient': np.abs(model.coef_)
    }).sort_values('Abs_Coefficient', ascending=False)
    
    print(coef_df.to_string(index=False))
    print(f"\nIntercept: {model.intercept_:.4f}")
    
    # Visualizations
    os.makedirs('outputs', exist_ok=True)
    
    plot_feature_importance(model.coef_, features, 'outputs/problem8_coefficients.png')
    plot_residuals(y_test, y_pred, 'outputs/problem8_residuals.png')
    
    print("\n✓ PROBLEM 8 COMPLETED!")

if __name__ == "__main__":
    main()
