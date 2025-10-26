"""
Unit 1 - Problem 4: Vehicle Fuel Efficiency Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_vehicle_data

sns.set_style('whitegrid')

def main():
    print("\n" + "="*80)
    print("UNIT 1 - PROBLEM 4: VEHICLE FUEL EFFICIENCY ANALYSIS")
    print("="*80 + "\n")
    
    # Load data
    print("Generating vehicle data...")
    df = generate_vehicle_data(n_vehicles=400)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/vehicle_data.csv', index=False)
    print("✓ Generated and saved to data/vehicle_data.csv\n")
    
    # Task 1: Explore and clean
    print("="*80)
    print("TASK 1: EXPLORE AND CLEAN")
    print("="*80)
    print(f"\nDataset shape: {df.shape}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    print(f"\nMissing values:\n{df.isnull().sum()}")
    print(f"\nData types:\n{df.dtypes}")
    
    # Task 2: Descriptive analysis
    print("\n" + "="*80)
    print("TASK 2: DESCRIPTIVE ANALYSIS")
    print("="*80)
    print(f"\nMileage Statistics:")
    print(f"Mean: {df['Mileage'].mean():.2f} km/l")
    print(f"Median: {df['Mileage'].median():.2f} km/l")
    print(f"Std Dev: {df['Mileage'].std():.2f}")
    
    print(f"\nPrice Statistics:")
    print(f"Mean: ₹{df['Price'].mean():,.2f}")
    print(f"Median: ₹{df['Price'].median():,.2f}")
    print(f"Std Dev: ₹{df['Price'].std():,.2f}")
    
    print(f"\nFuel Efficiency by Manufacturer:")
    mfr_mileage = df.groupby('Manufacturer')['Mileage'].agg(['min', 'max', 'mean'])
    print(mfr_mileage.round(2))
    
    # Task 3: Relationships
    print("\n" + "="*80)
    print("TASK 3: RELATIONSHIPS")
    print("="*80)
    print(f"\nCorrelation with Mileage:")
    correlations = df[['Engine_Size', 'Horsepower', 'Weight', 'Mileage']].corr()['Mileage'].sort_values(ascending=False)
    print(correlations)
    
    print(f"\nAverage Mileage by Fuel Type:")
    fuel_mileage = df.groupby('Fuel_Type')['Mileage'].mean().sort_values(ascending=False)
    for fuel, avg_mileage in fuel_mileage.items():
        print(f"{fuel}: {avg_mileage:.2f} km/l")
    
    best_fuel = fuel_mileage.idxmax()
    print(f"\n✓ Best fuel type for mileage: {best_fuel}")
    
    # Task 4: Group insights
    print("\n" + "="*80)
    print("TASK 4: GROUP INSIGHTS")
    print("="*80)
    print(f"\nAverage Price per Manufacturer:")
    mfr_price = df.groupby('Manufacturer')['Price'].mean().sort_values(ascending=False)
    for mfr, avg_price in mfr_price.items():
        print(f"{mfr}: ₹{avg_price:,.2f}")
    
    print(f"\nAverage Mileage per Fuel Type:")
    for fuel, avg_mileage in fuel_mileage.items():
        print(f"{fuel}: {avg_mileage:.2f} km/l")
    
    # Task 5: Visualization
    print("\n" + "="*80)
    print("TASK 5: VISUALIZATION")
    print("="*80)
    os.makedirs('outputs', exist_ok=True)
    
    # Scatter plot: Horsepower vs Mileage
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Horsepower'], df['Mileage'], alpha=0.6, c=df['Mileage'], 
                cmap='RdYlGn', s=50, edgecolors='black', linewidth=0.5)
    plt.colorbar(label='Mileage (km/l)')
    plt.title('Horsepower vs Mileage', fontsize=16, fontweight='bold')
    plt.xlabel('Horsepower', fontsize=12)
    plt.ylabel('Mileage (km/l)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('outputs/problem4_horsepower_vs_mileage.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem4_horsepower_vs_mileage.png")
    plt.close()
    
    # Bar chart: Average Mileage by Fuel Type
    plt.figure(figsize=(10, 6))
    fuel_mileage.plot(kind='bar', color=['#e74c3c', '#3498db', '#2ecc71', '#f39c12'], edgecolor='black')
    plt.title('Average Mileage by Fuel Type', fontsize=16, fontweight='bold')
    plt.xlabel('Fuel Type', fontsize=12)
    plt.ylabel('Average Mileage (km/l)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('outputs/problem4_mileage_by_fuel.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem4_mileage_by_fuel.png")
    plt.close()
    
    print("\n" + "="*80)
    print("✓ PROBLEM 4 COMPLETED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    main()
