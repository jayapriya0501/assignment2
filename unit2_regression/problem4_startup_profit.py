"""
Unit 2 - Problem 4: Startup Profit Prediction
Level 2: Intermediate Applications - Multiple Linear Regression with Feature Scaling
"""

import pandas as pd
import numpy as np
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_startup_profit_data
from utils.regression_utils import calculate_metrics, print_metrics, plot_regression_results

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 4: STARTUP PROFIT PREDICTION")
    print("Multiple Linear Regression with Feature Scaling")
    print("="*80 + "\n")
    
    df = generate_startup_profit_data(n_samples=50)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/startup_profit.csv', index=False)
    print("✓ Data saved\n")
    
    print(df.head())
    print(f"\nStatistics:\n{df.describe()}")
    
    X = df[['RD_Spend', 'Administration', 'Marketing_Spend']].values
    y = df['Profit'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Feature Scaling
    print("\n" + "="*80)
    print("APPLYING FEATURE SCALING")
    print("="*80)
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print("✓ Features scaled using StandardScaler")
    
    # Model without scaling
    print("\n--- Model WITHOUT Scaling ---")
    model_unscaled = LinearRegression()
    model_unscaled.fit(X_train, y_train)
    y_pred_unscaled = model_unscaled.predict(X_test)
    metrics_unscaled = calculate_metrics(y_test, y_pred_unscaled)
    print_metrics(metrics_unscaled, "Unscaled Model")
    
    # Model with scaling
    print("\n--- Model WITH Scaling ---")
    model_scaled = LinearRegression()
    model_scaled.fit(X_train_scaled, y_train)
    y_pred_scaled = model_scaled.predict(X_test_scaled)
    metrics_scaled = calculate_metrics(y_test, y_pred_scaled)
    print_metrics(metrics_scaled, "Scaled Model")
    
    print("\n" + "="*80)
    print("COMPARISON")
    print("="*80)
    print(f"MSE Improvement: {((metrics_unscaled['MSE'] - metrics_scaled['MSE']) / metrics_unscaled['MSE'] * 100):.2f}%")
    
    # Visualize
    os.makedirs('outputs', exist_ok=True)
    
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 6))
    plt.scatter(y_test, y_pred_scaled, alpha=0.6, s=100, edgecolors='black')
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
    plt.xlabel('Actual Profit', fontsize=12)
    plt.ylabel('Predicted Profit', fontsize=12)
    plt.title('Startup Profit: Actual vs Predicted', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('outputs/problem4_profit_prediction.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: outputs/problem4_profit_prediction.png")
    plt.close()
    
    print("\n✓ PROBLEM 4 COMPLETED!")

if __name__ == "__main__":
    main()
