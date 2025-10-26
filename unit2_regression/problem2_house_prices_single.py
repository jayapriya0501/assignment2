"""
Unit 2 - Problem 2: Predict House Prices (Single Feature)
Level 1: Basic Understanding
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_house_prices_single
from utils.regression_utils import calculate_metrics, print_metrics, plot_regression_results

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 2: PREDICT HOUSE PRICES (SINGLE FEATURE)")
    print("="*80 + "\n")
    
    df = generate_house_prices_single(n_samples=200)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/house_prices_single.csv', index=False)
    print("✓ Data saved to data/house_prices_single.csv\n")
    
    X = df[['Area_SqFt']].values
    y = df['Price'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    train_metrics = calculate_metrics(y_train, y_train_pred)
    test_metrics = calculate_metrics(y_test, y_test_pred)
    
    print_metrics(train_metrics, "Training Metrics")
    print_metrics(test_metrics, "Test Metrics")
    
    print(f"\nModel: Price = {model.intercept_:.2f} + {model.coef_[0]:.2f} * Area")
    
    # Discuss overfitting/underfitting
    print("\n" + "="*80)
    print("OVERFITTING/UNDERFITTING ANALYSIS")
    print("="*80)
    
    train_r2 = train_metrics['R2']
    test_r2 = test_metrics['R2']
    
    if abs(train_r2 - test_r2) < 0.05:
        print("✓ Model is well-fitted (similar train/test R²)")
    elif train_r2 > test_r2 + 0.1:
        print("⚠ Possible overfitting (train R² >> test R²)")
    elif train_r2 < 0.5:
        print("⚠ Possible underfitting (low train R²)")
    
    os.makedirs('outputs', exist_ok=True)
    plot_regression_results(X_test, y_test, y_test_pred, 'Area (sq.ft)', 'Price (₹)',
                           'outputs/problem2_house_prices.png', 'House Price Prediction')
    
    print("\n✓ PROBLEM 2 COMPLETED!")

if __name__ == "__main__":
    main()
