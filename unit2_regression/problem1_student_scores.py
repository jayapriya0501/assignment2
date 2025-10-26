"""
Unit 2 - Problem 1: Predict Student Scores (Simple Linear Regression)
Level 1: Basic Understanding
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_student_scores_data
from utils.regression_utils import calculate_metrics, print_metrics, plot_regression_results, plot_residuals

sns.set_style('whitegrid')

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 1: PREDICT STUDENT SCORES")
    print("Simple Linear Regression: Hours Studied vs Exam Score")
    print("="*80 + "\n")
    
    # Generate data
    print("Generating student scores data...")
    df = generate_student_scores_data(n_samples=100)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/student_scores.csv', index=False)
    print("✓ Generated and saved to data/student_scores.csv\n")
    
    print("Dataset preview:")
    print(df.head(10))
    print(f"\nDataset shape: {df.shape}")
    print(f"\nStatistics:\n{df.describe()}")
    
    # Prepare data
    X = df[['Hours_Studied']].values
    y = df['Exam_Score'].values
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"\nTraining set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Build model
    print("\n" + "="*80)
    print("BUILDING LINEAR REGRESSION MODEL")
    print("="*80)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    print(f"\nModel Parameters:")
    print(f"Coefficient (slope): {model.coef_[0]:.4f}")
    print(f"Intercept: {model.intercept_:.4f}")
    print(f"\nEquation: Exam_Score = {model.intercept_:.4f} + {model.coef_[0]:.4f} * Hours_Studied")
    
    # Make predictions
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    # Evaluate model
    print("\n" + "="*80)
    print("MODEL EVALUATION")
    print("="*80)
    
    train_metrics = calculate_metrics(y_train, y_train_pred)
    test_metrics = calculate_metrics(y_test, y_test_pred)
    
    print_metrics(train_metrics, "Training Set Metrics")
    print_metrics(test_metrics, "Test Set Metrics")
    
    # Interpretation
    print("\n" + "="*80)
    print("INTERPRETATION")
    print("="*80)
    
    if test_metrics['R2'] > 0.8:
        print("✓ Excellent model fit (R² > 0.8)")
    elif test_metrics['R2'] > 0.6:
        print("✓ Good model fit (R² > 0.6)")
    else:
        print("⚠ Moderate model fit (R² < 0.6)")
    
    print(f"\nFor every additional hour studied, exam score increases by {model.coef_[0]:.2f} points on average.")
    
    # Visualizations
    print("\n" + "="*80)
    print("GENERATING VISUALIZATIONS")
    print("="*80)
    
    os.makedirs('outputs', exist_ok=True)
    
    # Plot regression results
    plot_regression_results(
        X_test, y_test, y_test_pred,
        feature_name='Hours Studied',
        target_name='Exam Score',
        save_path='outputs/problem1_regression_results.png',
        title='Student Scores Prediction'
    )
    
    # Plot residuals
    plot_residuals(y_test, y_test_pred, save_path='outputs/problem1_residuals.png')
    
    # Make sample predictions
    print("\n" + "="*80)
    print("SAMPLE PREDICTIONS")
    print("="*80)
    
    sample_hours = np.array([[2], [5], [8], [10]])
    sample_predictions = model.predict(sample_hours)
    
    print("\nPredicted exam scores for different study hours:")
    for hours, score in zip(sample_hours.flatten(), sample_predictions):
        print(f"  {hours} hours → {score:.2f} points")
    
    print("\n" + "="*80)
    print("✓ PROBLEM 1 COMPLETED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    main()
