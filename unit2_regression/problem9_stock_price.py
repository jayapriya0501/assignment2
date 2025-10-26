"""
Unit 2 - Problem 9: Stock Price Trend Estimation
Level 4: Advanced - Linear vs Polynomial Regression
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_stock_price_data
from utils.regression_utils import calculate_metrics, print_metrics

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 9: STOCK PRICE TREND ESTIMATION")
    print("Linear vs Polynomial Regression")
    print("="*80 + "\n")
    
    df = generate_stock_price_data(n_samples=250)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/stock_prices.csv', index=False)
    print("✓ Data saved\n")
    
    print(df.head(10))
    
    X = df[['Previous_Close']].values
    y = df['Next_Close'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Linear Regression
    print("\n" + "="*80)
    print("1. LINEAR REGRESSION")
    print("="*80)
    
    model_linear = LinearRegression()
    model_linear.fit(X_train, y_train)
    y_pred_linear = model_linear.predict(X_test)
    
    metrics_linear = calculate_metrics(y_test, y_pred_linear)
    print_metrics(metrics_linear, "Linear Model")
    
    # Polynomial Regression (degree 2)
    print("\n" + "="*80)
    print("2. POLYNOMIAL REGRESSION (Degree 2)")
    print("="*80)
    
    poly_features = PolynomialFeatures(degree=2)
    X_train_poly = poly_features.fit_transform(X_train)
    X_test_poly = poly_features.transform(X_test)
    
    model_poly = LinearRegression()
    model_poly.fit(X_train_poly, y_train)
    y_pred_poly = model_poly.predict(X_test_poly)
    
    metrics_poly = calculate_metrics(y_test, y_pred_poly)
    print_metrics(metrics_poly, "Polynomial Model")
    
    # Polynomial Regression (degree 3)
    print("\n" + "="*80)
    print("3. POLYNOMIAL REGRESSION (Degree 3)")
    print("="*80)
    
    poly_features_3 = PolynomialFeatures(degree=3)
    X_train_poly3 = poly_features_3.fit_transform(X_train)
    X_test_poly3 = poly_features_3.transform(X_test)
    
    model_poly3 = LinearRegression()
    model_poly3.fit(X_train_poly3, y_train)
    y_pred_poly3 = model_poly3.predict(X_test_poly3)
    
    metrics_poly3 = calculate_metrics(y_test, y_pred_poly3)
    print_metrics(metrics_poly3, "Polynomial Model (Degree 3)")
    
    # Comparison
    print("\n" + "="*80)
    print("MODEL COMPARISON & SUITABILITY ANALYSIS")
    print("="*80)
    
    comparison = pd.DataFrame({
        'Model': ['Linear', 'Polynomial (deg 2)', 'Polynomial (deg 3)'],
        'MSE': [metrics_linear['MSE'], metrics_poly['MSE'], metrics_poly3['MSE']],
        'R²': [metrics_linear['R2'], metrics_poly['R2'], metrics_poly3['R2']]
    })
    
    print(comparison.to_string(index=False))
    
    print("\n✓ Interpretation:")
    if metrics_linear['R2'] > 0.9:
        print("  Linear model is highly suitable for this data (R² > 0.9)")
    elif metrics_poly['R2'] > metrics_linear['R2'] + 0.05:
        print("  Polynomial model provides better fit than linear")
    else:
        print("  Linear model is reasonably suitable for stock price prediction")
    
    # Visualization
    os.makedirs('outputs', exist_ok=True)
    
    plt.figure(figsize=(15, 5))
    
    # Sort for better visualization
    sort_idx = np.argsort(X_test.flatten())
    X_test_sorted = X_test[sort_idx]
    y_test_sorted = y_test[sort_idx]
    y_pred_linear_sorted = y_pred_linear[sort_idx]
    y_pred_poly_sorted = y_pred_poly[sort_idx]
    y_pred_poly3_sorted = y_pred_poly3[sort_idx]
    
    plt.subplot(1, 3, 1)
    plt.scatter(X_test, y_test, alpha=0.5, label='Actual')
    plt.plot(X_test_sorted, y_pred_linear_sorted, 'r-', linewidth=2, label='Linear')
    plt.xlabel('Previous Close')
    plt.ylabel('Next Close')
    plt.title('Linear Regression', fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 3, 2)
    plt.scatter(X_test, y_test, alpha=0.5, label='Actual')
    plt.plot(X_test_sorted, y_pred_poly_sorted, 'g-', linewidth=2, label='Polynomial (2)')
    plt.xlabel('Previous Close')
    plt.ylabel('Next Close')
    plt.title('Polynomial Regression (Degree 2)', fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 3, 3)
    plt.scatter(X_test, y_test, alpha=0.5, label='Actual')
    plt.plot(X_test_sorted, y_pred_poly3_sorted, 'b-', linewidth=2, label='Polynomial (3)')
    plt.xlabel('Previous Close')
    plt.ylabel('Next Close')
    plt.title('Polynomial Regression (Degree 3)', fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('outputs/problem9_stock_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: outputs/problem9_stock_comparison.png")
    plt.close()
    
    print("\n✓ PROBLEM 9 COMPLETED!")

if __name__ == "__main__":
    main()
