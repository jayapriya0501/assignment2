"""
Unit 2 - Problem 10: Energy Consumption Prediction
Level 4: Advanced - Model Assumptions Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from scipy import stats

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_energy_consumption_data
from utils.regression_utils import calculate_metrics, print_metrics, plot_residuals

def check_assumptions(X, y, y_pred, feature_names):
    """Check linear regression assumptions"""
    residuals = y - y_pred
    
    print("\n" + "="*80)
    print("MODEL ASSUMPTIONS ANALYSIS")
    print("="*80)
    
    # 1. Linearity
    print("\n1. LINEARITY")
    print("   Checking if relationships are linear...")
    correlations = []
    for i, name in enumerate(feature_names):
        corr = np.corrcoef(X[:, i], y)[0, 1]
        correlations.append(corr)
        print(f"   {name}: correlation = {corr:.4f}")
    
    if all(abs(c) > 0.1 for c in correlations):
        print("   ✓ Linear relationships detected")
    else:
        print("   ⚠ Some features show weak linear relationship")
    
    # 2. Normality of residuals
    print("\n2. NORMALITY OF RESIDUALS")
    _, p_value = stats.shapiro(residuals[:5000] if len(residuals) > 5000 else residuals)
    print(f"   Shapiro-Wilk test p-value: {p_value:.4f}")
    
    if p_value > 0.05:
        print("   ✓ Residuals appear normally distributed (p > 0.05)")
    else:
        print("   ⚠ Residuals may not be normally distributed (p < 0.05)")
    
    # 3. Homoscedasticity
    print("\n3. HOMOSCEDASTICITY (Constant Variance)")
    print(f"   Residual std deviation: {np.std(residuals):.4f}")
    
    # Split residuals into groups and check variance
    sorted_indices = np.argsort(y_pred)
    n = len(residuals)
    group1_var = np.var(residuals[sorted_indices[:n//3]])
    group2_var = np.var(residuals[sorted_indices[n//3:2*n//3]])
    group3_var = np.var(residuals[sorted_indices[2*n//3:]])
    
    print(f"   Variance in lower predictions: {group1_var:.4f}")
    print(f"   Variance in middle predictions: {group2_var:.4f}")
    print(f"   Variance in upper predictions: {group3_var:.4f}")
    
    max_var_ratio = max(group1_var, group2_var, group3_var) / min(group1_var, group2_var, group3_var)
    if max_var_ratio < 3:
        print("   ✓ Variance appears constant (ratio < 3)")
    else:
        print("   ⚠ Possible heteroscedasticity detected")
    
    # 4. Multicollinearity
    print("\n4. MULTICOLLINEARITY")
    correlation_matrix = np.corrcoef(X.T)
    
    high_corr = []
    for i in range(len(feature_names)):
        for j in range(i+1, len(feature_names)):
            if abs(correlation_matrix[i, j]) > 0.8:
                high_corr.append((feature_names[i], feature_names[j], correlation_matrix[i, j]))
    
    if high_corr:
        print("   ⚠ High correlations detected:")
        for f1, f2, corr in high_corr:
            print(f"     {f1} <-> {f2}: {corr:.4f}")
    else:
        print("   ✓ No severe multicollinearity detected")
    
    return residuals

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 10: ENERGY CONSUMPTION PREDICTION")
    print("Advanced: Model Assumptions Analysis")
    print("="*80 + "\n")
    
    df = generate_energy_consumption_data(n_samples=400)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/energy_consumption.csv', index=False)
    print("✓ Data saved\n")
    
    print(df.head())
    print(f"\nCorrelation matrix:\n{df.corr()}")
    
    X = df[['Temperature', 'Hour', 'Humidity']].values
    y = df['Energy_Usage'].values
    feature_names = ['Temperature', 'Hour', 'Humidity']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Build model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    # Evaluate
    train_metrics = calculate_metrics(y_train, y_train_pred)
    test_metrics = calculate_metrics(y_test, y_test_pred)
    
    print_metrics(train_metrics, "Training Metrics")
    print_metrics(test_metrics, "Test Metrics")
    
    # Check assumptions
    residuals = check_assumptions(X_test, y_test, y_test_pred, feature_names)
    
    # Visualizations
    print("\n" + "="*80)
    print("GENERATING VISUALIZATIONS")
    print("="*80)
    
    os.makedirs('outputs', exist_ok=True)
    
    # Residual plots
    plot_residuals(y_test, y_test_pred, 'outputs/problem10_residuals.png')
    
    # Additional diagnostic plots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Q-Q plot
    stats.probplot(residuals, dist="norm", plot=axes[0, 0])
    axes[0, 0].set_title('Q-Q Plot', fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Residuals vs Fitted
    axes[0, 1].scatter(y_test_pred, residuals, alpha=0.6)
    axes[0, 1].axhline(y=0, color='red', linestyle='--', linewidth=2)
    axes[0, 1].set_xlabel('Fitted Values')
    axes[0, 1].set_ylabel('Residuals')
    axes[0, 1].set_title('Residuals vs Fitted', fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Scale-Location plot
    standardized_residuals = residuals / np.std(residuals)
    axes[1, 0].scatter(y_test_pred, np.sqrt(np.abs(standardized_residuals)), alpha=0.6)
    axes[1, 0].set_xlabel('Fitted Values')
    axes[1, 0].set_ylabel('√|Standardized Residuals|')
    axes[1, 0].set_title('Scale-Location Plot', fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Correlation heatmap
    corr_matrix = df.corr()
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                center=0, ax=axes[1, 1], cbar_kws={'label': 'Correlation'})
    axes[1, 1].set_title('Feature Correlation Heatmap', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('outputs/problem10_diagnostics.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem10_diagnostics.png")
    plt.close()
    
    # Feature coefficients
    print("\n" + "="*80)
    print("FEATURE COEFFICIENTS")
    print("="*80)
    
    for name, coef in zip(feature_names, model.coef_):
        print(f"{name}: {coef:.4f}")
    print(f"Intercept: {model.intercept_:.4f}")
    
    print("\n✓ PROBLEM 10 COMPLETED!")

if __name__ == "__main__":
    main()
