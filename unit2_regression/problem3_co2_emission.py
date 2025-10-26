"""
Unit 2 - Problem 3: Predict CO₂ Emission of Cars
Level 2: Intermediate Applications - Multiple Linear Regression
"""

import pandas as pd
import numpy as np
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_co2_emission_data
from utils.regression_utils import calculate_metrics, print_metrics, plot_feature_importance

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 3: PREDICT CO₂ EMISSION")
    print("Multiple Linear Regression")
    print("="*80 + "\n")
    
    df = generate_co2_emission_data(n_samples=300)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/co2_emission.csv', index=False)
    print("✓ Data saved\n")
    
    print(df.head())
    print(f"\nCorrelation matrix:\n{df.corr()}")
    
    X = df[['Engine_Size', 'Fuel_Consumption']].values
    y = df['CO2_Emission'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    metrics = calculate_metrics(y_test, y_pred)
    print_metrics(metrics)
    
    print("\n" + "="*80)
    print("FEATURE CONTRIBUTION ANALYSIS")
    print("="*80)
    
    print(f"\nCoefficients:")
    print(f"  Engine_Size: {model.coef_[0]:.4f}")
    print(f"  Fuel_Consumption: {model.coef_[1]:.4f}")
    print(f"  Intercept: {model.intercept_:.4f}")
    
    # Determine most important feature
    abs_coef = np.abs(model.coef_)
    features = ['Engine_Size', 'Fuel_Consumption']
    most_important_idx = np.argmax(abs_coef)
    
    print(f"\n✓ Most contributing variable: {features[most_important_idx]}")
    print(f"  (Coefficient magnitude: {abs_coef[most_important_idx]:.4f})")
    
    os.makedirs('outputs', exist_ok=True)
    plot_feature_importance(model.coef_, features, 'outputs/problem3_feature_importance.png')
    
    print("\n✓ PROBLEM 3 COMPLETED!")

if __name__ == "__main__":
    main()
