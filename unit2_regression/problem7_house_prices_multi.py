"""
Unit 2 - Problem 7: Predict House Prices (Multiple Features)
Level 4: Advanced - Implementation from Scratch + Ridge/Lasso
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.regression_utils import LinearRegressionFromScratch, calculate_metrics, print_metrics

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 7: HOUSE PRICES (MULTIPLE FEATURES)")
    print("Advanced: From Scratch + Ridge + Lasso Comparison")
    print("="*80 + "\n")
    
    # Load California Housing dataset
    print("Loading California Housing dataset...")
    housing = fetch_california_housing()
    df = pd.DataFrame(housing.data, columns=housing.feature_names)
    df['Price'] = housing.target
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/california_housing.csv', index=False)
    print("✓ Data saved\n")
    
    print(f"Dataset shape: {df.shape}")
    print(f"\nFeatures: {list(housing.feature_names)}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    
    # Prepare data
    X = housing.data
    y = housing.target
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print(f"\nTraining set: {X_train.shape}")
    print(f"Test set: {X_test.shape}")
    
    # 1. Linear Regression from Scratch
    print("\n" + "="*80)
    print("1. LINEAR REGRESSION FROM SCRATCH")
    print("="*80)
    
    model_scratch = LinearRegressionFromScratch(learning_rate=0.01, n_iterations=1000)
    model_scratch.fit(X_train_scaled, y_train)
    
    y_pred_scratch = model_scratch.predict(X_test_scaled)
    metrics_scratch = calculate_metrics(y_test, y_pred_scratch)
    print_metrics(metrics_scratch, "From Scratch Model")
    
    # Save cost history plot
    os.makedirs('outputs', exist_ok=True)
    model_scratch.plot_cost_history('outputs/problem7_cost_history.png')
    
    # 2. Sklearn Linear Regression
    print("\n" + "="*80)
    print("2. SKLEARN LINEAR REGRESSION")
    print("="*80)
    
    model_sklearn = LinearRegression()
    model_sklearn.fit(X_train_scaled, y_train)
    
    y_pred_sklearn = model_sklearn.predict(X_test_scaled)
    metrics_sklearn = calculate_metrics(y_test, y_pred_sklearn)
    print_metrics(metrics_sklearn, "Sklearn Model")
    
    # 3. Ridge Regression
    print("\n" + "="*80)
    print("3. RIDGE REGRESSION (L2 Regularization)")
    print("="*80)
    
    model_ridge = Ridge(alpha=1.0)
    model_ridge.fit(X_train_scaled, y_train)
    
    y_pred_ridge = model_ridge.predict(X_test_scaled)
    metrics_ridge = calculate_metrics(y_test, y_pred_ridge)
    print_metrics(metrics_ridge, "Ridge Model")
    
    # 4. Lasso Regression
    print("\n" + "="*80)
    print("4. LASSO REGRESSION (L1 Regularization)")
    print("="*80)
    
    model_lasso = Lasso(alpha=0.1)
    model_lasso.fit(X_train_scaled, y_train)
    
    y_pred_lasso = model_lasso.predict(X_test_scaled)
    metrics_lasso = calculate_metrics(y_test, y_pred_lasso)
    print_metrics(metrics_lasso, "Lasso Model")
    
    # Comparison
    print("\n" + "="*80)
    print("MODEL COMPARISON")
    print("="*80)
    
    comparison_df = pd.DataFrame({
        'Model': ['From Scratch', 'Sklearn LR', 'Ridge', 'Lasso'],
        'MSE': [metrics_scratch['MSE'], metrics_sklearn['MSE'], metrics_ridge['MSE'], metrics_lasso['MSE']],
        'RMSE': [metrics_scratch['RMSE'], metrics_sklearn['RMSE'], metrics_ridge['RMSE'], metrics_lasso['RMSE']],
        'R²': [metrics_scratch['R2'], metrics_sklearn['R2'], metrics_ridge['R2'], metrics_lasso['R2']]
    })
    
    print(comparison_df.to_string(index=False))
    
    best_model_idx = comparison_df['R²'].idxmax()
    best_model = comparison_df.loc[best_model_idx, 'Model']
    print(f"\n✓ Best performing model: {best_model}")
    
    # Visualize comparison
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    plt.bar(comparison_df['Model'], comparison_df['MSE'], color=['blue', 'green', 'orange', 'red'], edgecolor='black')
    plt.ylabel('MSE', fontsize=12)
    plt.title('MSE Comparison', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3, axis='y')
    
    plt.subplot(1, 2, 2)
    plt.bar(comparison_df['Model'], comparison_df['R²'], color=['blue', 'green', 'orange', 'red'], edgecolor='black')
    plt.ylabel('R² Score', fontsize=12)
    plt.title('R² Score Comparison', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('outputs/problem7_model_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: outputs/problem7_model_comparison.png")
    plt.close()
    
    # Feature importance from Lasso (shows feature selection)
    print("\n" + "="*80)
    print("LASSO FEATURE SELECTION")
    print("="*80)
    
    feature_importance = pd.DataFrame({
        'Feature': housing.feature_names,
        'Coefficient': model_lasso.coef_
    }).sort_values('Coefficient', key=abs, ascending=False)
    
    print(feature_importance.to_string(index=False))
    
    non_zero = (model_lasso.coef_ != 0).sum()
    print(f"\n✓ Lasso selected {non_zero}/{len(housing.feature_names)} features")
    
    print("\n✓ PROBLEM 7 COMPLETED!")

if __name__ == "__main__":
    main()
