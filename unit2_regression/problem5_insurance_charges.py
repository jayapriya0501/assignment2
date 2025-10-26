"""
Unit 2 - Problem 5: Predict Health Insurance Charges
Level 3: Real-World Data
"""

import pandas as pd
import numpy as np
import os
import sys
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.regression_utils import calculate_metrics, print_metrics

def generate_insurance_data(n_samples=1000):
    """Generate synthetic insurance data"""
    np.random.seed(42)
    
    age = np.random.randint(18, 65, n_samples)
    bmi = np.random.normal(30, 6, n_samples).clip(15, 50)
    children = np.random.randint(0, 5, n_samples)
    smoker = np.random.choice(['yes', 'no'], n_samples, p=[0.2, 0.8])
    region = np.random.choice(['northeast', 'northwest', 'southeast', 'southwest'], n_samples)
    sex = np.random.choice(['male', 'female'], n_samples)
    
    # Calculate charges based on features
    charges = (
        250 * age +
        400 * bmi +
        500 * children +
        np.where(smoker == 'yes', 23000, 0) +
        np.random.normal(0, 3000, n_samples)
    ).clip(1000, 65000)
    
    return pd.DataFrame({
        'age': age,
        'sex': sex,
        'bmi': bmi.round(1),
        'children': children,
        'smoker': smoker,
        'region': region,
        'charges': charges.round(2)
    })

def main():
    print("\n" + "="*80)
    print("UNIT 2 - PROBLEM 5: PREDICT HEALTH INSURANCE CHARGES")
    print("Real-World Data with Categorical Variables")
    print("="*80 + "\n")
    
    df = generate_insurance_data(n_samples=1000)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/insurance.csv', index=False)
    print("✓ Data saved to data/insurance.csv\n")
    
    print("Dataset preview:")
    print(df.head())
    print(f"\nShape: {df.shape}")
    print(f"\nData types:\n{df.dtypes}")
    print(f"\nStatistics:\n{df.describe()}")
    
    # Handle categorical variables
    print("\n" + "="*80)
    print("HANDLING CATEGORICAL VARIABLES")
    print("="*80)
    
    df_encoded = df.copy()
    
    # Label encoding for binary variables
    le_sex = LabelEncoder()
    le_smoker = LabelEncoder()
    
    df_encoded['sex'] = le_sex.fit_transform(df['sex'])
    df_encoded['smoker'] = le_smoker.fit_transform(df['smoker'])
    
    # One-hot encoding for region
    df_encoded = pd.get_dummies(df_encoded, columns=['region'], drop_first=True)
    
    print("✓ Categorical variables encoded")
    print(f"New columns: {list(df_encoded.columns)}")
    
    # Prepare data
    X = df_encoded.drop('charges', axis=1).values
    y = df_encoded['charges'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"\nTraining set: {X_train.shape}")
    print(f"Test set: {X_test.shape}")
    
    # Build model
    print("\n" + "="*80)
    print("BUILDING LINEAR REGRESSION MODEL")
    print("="*80)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    train_metrics = calculate_metrics(y_train, y_train_pred)
    test_metrics = calculate_metrics(y_test, y_test_pred)
    
    print_metrics(train_metrics, "Training Set Metrics")
    print_metrics(test_metrics, "Test Set Metrics")
    
    # Compare MSE
    print("\n" + "="*80)
    print("TRAIN VS TEST COMPARISON")
    print("="*80)
    
    mse_diff = abs(train_metrics['MSE'] - test_metrics['MSE'])
    mse_diff_pct = (mse_diff / train_metrics['MSE']) * 100
    
    print(f"MSE Difference: {mse_diff:.2f} ({mse_diff_pct:.2f}%)")
    
    if mse_diff_pct < 10:
        print("✓ Model generalizes well (small train/test MSE difference)")
    else:
        print("⚠ Significant difference between train and test MSE")
    
    # Discuss categorical variables impact
    print("\n" + "="*80)
    print("CATEGORICAL VARIABLES IMPACT")
    print("="*80)
    
    feature_names = ['age', 'sex', 'bmi', 'children', 'smoker'] + [col for col in df_encoded.columns if 'region_' in col]
    
    print("\nFeature coefficients:")
    for name, coef in zip(feature_names, model.coef_):
        print(f"  {name}: {coef:.2f}")
    
    # Find most impactful feature
    abs_coef = np.abs(model.coef_)
    most_important_idx = np.argmax(abs_coef)
    print(f"\n✓ Most impactful feature: {feature_names[most_important_idx]}")
    print(f"  (Coefficient: {model.coef_[most_important_idx]:.2f})")
    
    # Sample predictions
    print("\n" + "="*80)
    print("SAMPLE PREDICTIONS")
    print("="*80)
    
    print("\nPredicting charges for sample profiles:")
    samples = [
        "25-year-old non-smoker",
        "45-year-old smoker",
        "60-year-old non-smoker"
    ]
    
    for i, sample in enumerate(samples[:3]):
        print(f"{i+1}. {sample}: ₹{y_test_pred[i]:,.2f} (Actual: ₹{y_test[i]:,.2f})")
    
    print("\n✓ PROBLEM 5 COMPLETED!")

if __name__ == "__main__":
    main()
