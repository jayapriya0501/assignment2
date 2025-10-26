"""
Unit 2 - Problem 6: Predict Salary from Experience
Level 3: Real-World Data
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_salary_data
from utils.regression_utils import calculate_metrics, print_metrics, plot_regression_results, plot_residuals

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 6: PREDICT SALARY FROM EXPERIENCE")
    print("="*80 + "\n")
    
    df = generate_salary_data(n_samples=100)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/salary_experience.csv', index=False)
    print("✓ Data saved\n")
    
    print(df.head(10))
    print(f"\nCorrelation: {df.corr().iloc[0, 1]:.4f}")
    
    X = df[['Years_Experience']].values
    y = df['Salary'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    train_metrics = calculate_metrics(y_train, y_train_pred)
    test_metrics = calculate_metrics(y_test, y_test_pred)
    
    print_metrics(train_metrics, "Training Metrics")
    print_metrics(test_metrics, "Test Metrics")
    
    print(f"\nModel: Salary = {model.intercept_:.2f} + {model.coef_[0]:.2f} * Experience")
    print(f"\nInterpretation: Each year of experience adds ₹{model.coef_[0]:,.2f} to salary")
    
    # Visualizations
    os.makedirs('outputs', exist_ok=True)
    
    plot_regression_results(X_test, y_test, y_test_pred, 'Years of Experience', 'Salary (₹)',
                           'outputs/problem6_salary_regression.png', 'Salary Prediction')
    
    plot_residuals(y_test, y_test_pred, 'outputs/problem6_residuals.png')
    
    # Residual distribution analysis
    residuals = y_test - y_test_pred
    print("\n" + "="*80)
    print("RESIDUAL ANALYSIS")
    print("="*80)
    print(f"Mean residual: {np.mean(residuals):.2f}")
    print(f"Std residual: {np.std(residuals):.2f}")
    print(f"Min residual: {np.min(residuals):.2f}")
    print(f"Max residual: {np.max(residuals):.2f}")
    
    print("\n✓ PROBLEM 6 COMPLETED!")

if __name__ == "__main__":
    main()
