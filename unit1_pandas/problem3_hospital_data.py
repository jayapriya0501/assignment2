"""
Unit 1 - Problem 3: Hospital Patient Data Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_hospital_data

sns.set_style('whitegrid')

def main():
    print("\n" + "="*80)
    print("UNIT 1 - PROBLEM 3: HOSPITAL PATIENT DATA ANALYSIS")
    print("="*80 + "\n")
    
    # Load data
    print("Generating hospital patient data...")
    df = generate_hospital_data(n_patients=800)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/hospital_data.csv', index=False)
    print("✓ Generated and saved to data/hospital_data.csv\n")
    
    # Task 1: Explore the dataset
    print("="*80)
    print("TASK 1: EXPLORE THE DATASET")
    print("="*80)
    print(f"\nDataset shape: {df.shape}")
    print(f"\nColumns: {list(df.columns)}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    print(f"\nData info:")
    print(df.info())
    print(f"\nMissing values:\n{df.isnull().sum()}")
    
    # Task 2: Basic descriptive statistics
    print("\n" + "="*80)
    print("TASK 2: BASIC DESCRIPTIVE STATISTICS")
    print("="*80)
    print(f"\nTreatment Cost Statistics:")
    print(f"Mean: ₹{df['Treatment_Cost'].mean():,.2f}")
    print(f"Median: ₹{df['Treatment_Cost'].median():,.2f}")
    print(f"Std Dev: ₹{df['Treatment_Cost'].std():,.2f}")
    print(f"Min: ₹{df['Treatment_Cost'].min():,.2f}")
    print(f"Max: ₹{df['Treatment_Cost'].max():,.2f}")
    
    print(f"\nAverage Length of Stay by Department:")
    dept_stay = df.groupby('Department')['Length_of_Stay'].mean().sort_values(ascending=False)
    for dept, avg_stay in dept_stay.items():
        print(f"{dept}: {avg_stay:.2f} days")
    
    # Task 3: Categorical summaries
    print("\n" + "="*80)
    print("TASK 3: CATEGORICAL SUMMARIES")
    print("="*80)
    print(f"\nPatients per Department:")
    dept_counts = df['Department'].value_counts()
    for dept, count in dept_counts.items():
        print(f"{dept}: {count} patients")
    
    print(f"\nRecovery Rate:")
    total_patients = len(df)
    recovered = len(df[df['Outcome'] == 'Recovered'])
    recovery_rate = (recovered / total_patients) * 100
    print(f"Total patients: {total_patients}")
    print(f"Recovered: {recovered}")
    print(f"Recovery rate: {recovery_rate:.2f}%")
    
    # Task 4: Group-based insights
    print("\n" + "="*80)
    print("TASK 4: GROUP-BASED INSIGHTS")
    print("="*80)
    print(f"\nAverage Cost per Department:")
    dept_cost = df.groupby('Department')['Treatment_Cost'].mean().sort_values(ascending=False)
    for dept, avg_cost in dept_cost.items():
        print(f"{dept}: ₹{avg_cost:,.2f}")
    
    print(f"\nAverage Stay Duration by Outcome:")
    outcome_stay = df.groupby('Outcome')['Length_of_Stay'].mean().sort_values(ascending=False)
    for outcome, avg_stay in outcome_stay.items():
        print(f"{outcome}: {avg_stay:.2f} days")
    
    print(f"\nGender-wise Statistics:")
    gender_stats = df.groupby('Gender')[['Treatment_Cost', 'Length_of_Stay']].mean()
    print(gender_stats.round(2))
    
    # Task 5: Visualization
    print("\n" + "="*80)
    print("TASK 5: VISUALIZATION")
    print("="*80)
    os.makedirs('outputs', exist_ok=True)
    
    # Pie chart for outcome distribution
    plt.figure(figsize=(8, 8))
    outcome_counts = df['Outcome'].value_counts()
    colors = ['#2ecc71', '#f39c12', '#e74c3c']
    plt.pie(outcome_counts, labels=outcome_counts.index, autopct='%1.1f%%', 
            colors=colors, startangle=90, explode=[0.05, 0.05, 0.05])
    plt.title('Patient Outcome Distribution', fontsize=16, fontweight='bold')
    plt.savefig('outputs/problem3_outcome_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem3_outcome_distribution.png")
    plt.close()
    
    # Bar plot of average treatment cost by department
    plt.figure(figsize=(10, 6))
    dept_cost.plot(kind='bar', color='coral', edgecolor='black')
    plt.title('Average Treatment Cost by Department', fontsize=16, fontweight='bold')
    plt.xlabel('Department', fontsize=12)
    plt.ylabel('Average Cost (₹)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('outputs/problem3_cost_by_department.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem3_cost_by_department.png")
    plt.close()
    
    print("\n" + "="*80)
    print("✓ PROBLEM 3 COMPLETED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    main()
