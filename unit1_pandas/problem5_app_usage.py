"""
Unit 1 - Problem 5: Mobile App User Behavior Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_app_usage_data

sns.set_style('whitegrid')

def main():
    print("\n" + "="*80)
    print("UNIT 1 - PROBLEM 5: MOBILE APP USER BEHAVIOR ANALYSIS")
    print("="*80 + "\n")
    
    # Load data
    print("Generating app usage data...")
    df = generate_app_usage_data(n_users=1000)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/app_usage.csv', index=False)
    print("✓ Generated and saved to data/app_usage.csv\n")
    
    # Task 1: Load and inspect data
    print("="*80)
    print("TASK 1: LOAD AND INSPECT DATA")
    print("="*80)
    print(f"\nNull values:\n{df.isnull().sum()}")
    print(f"\nData types:\n{df.dtypes}")
    print(f"\nSummary statistics:\n{df.describe()}")
    
    # Task 2: Descriptive analysis
    print("\n" + "="*80)
    print("TASK 2: DESCRIPTIVE ANALYSIS")
    print("="*80)
    print(f"\nAverage session duration: {df['Session_Duration'].mean():.2f} minutes")
    print(f"Average sessions per day: {df['Sessions_Per_Day'].mean():.2f}")
    
    print(f"\nCorrelations with Total_Spend:")
    correlations = df[['Session_Duration', 'Active_Days', 'Sessions_Per_Day', 'Total_Spend']].corr()['Total_Spend'].sort_values(ascending=False)
    print(correlations)
    
    # Task 3: Categorical insights
    print("\n" + "="*80)
    print("TASK 3: CATEGORICAL INSIGHTS")
    print("="*80)
    print(f"\nActive users by region:")
    region_users = df['Region'].value_counts()
    for region, count in region_users.items():
        print(f"{region}: {count} users")
    
    most_active_region = region_users.idxmax()
    print(f"\n✓ Most active region: {most_active_region}")
    
    print(f"\nTotal spend by platform:")
    platform_spend = df.groupby('Platform')['Total_Spend'].sum().sort_values(ascending=False)
    for platform, total in platform_spend.items():
        print(f"{platform}: ₹{total:,.2f}")
    
    highest_spend_platform = platform_spend.idxmax()
    print(f"\n✓ Platform with higher total spend: {highest_spend_platform}")
    
    # Task 4: Segmentation
    print("\n" + "="*80)
    print("TASK 4: SEGMENTATION")
    print("="*80)
    
    # Age groups
    age_bins = [0, 20, 35, 50, 100]
    age_labels = ['<20', '20-35', '36-50', '>50']
    df['Age_Group'] = pd.cut(df['Age'], bins=age_bins, labels=age_labels)
    
    print(f"\nAverage spend per age group:")
    age_spend = df.groupby('Age_Group')['Total_Spend'].mean()
    for age_group, avg_spend in age_spend.items():
        print(f"{age_group}: ₹{avg_spend:,.2f}")
    
    print(f"\nGender-wise statistics:")
    gender_stats = df.groupby('Gender')[['Session_Duration', 'Total_Spend']].mean()
    print(gender_stats.round(2))
    
    # Task 5: Visualization
    print("\n" + "="*80)
    print("TASK 5: VISUALIZATION")
    print("="*80)
    os.makedirs('outputs', exist_ok=True)
    
    # Bar chart: Average Spend by Platform
    plt.figure(figsize=(8, 6))
    platform_avg_spend = df.groupby('Platform')['Total_Spend'].mean()
    platform_avg_spend.plot(kind='bar', color=['#3498db', '#95a5a6'], edgecolor='black')
    plt.title('Average Spend by Platform', fontsize=16, fontweight='bold')
    plt.xlabel('Platform', fontsize=12)
    plt.ylabel('Average Spend (₹)', fontsize=12)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('outputs/problem5_spend_by_platform.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem5_spend_by_platform.png")
    plt.close()
    
    # Boxplot: Session Duration by Gender
    plt.figure(figsize=(10, 6))
    df.boxplot(column='Session_Duration', by='Gender', grid=False, patch_artist=True)
    plt.title('Session Duration by Gender', fontsize=16, fontweight='bold')
    plt.suptitle('')
    plt.xlabel('Gender', fontsize=12)
    plt.ylabel('Session Duration (minutes)', fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/problem5_session_by_gender.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem5_session_by_gender.png")
    plt.close()
    
    print("\n" + "="*80)
    print("✓ PROBLEM 5 COMPLETED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    main()
