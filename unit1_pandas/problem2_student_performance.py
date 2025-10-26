"""
Unit 1 - Problem 2: Analyzing Student Performance Dataset
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_generator import generate_student_performance_data

sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

def load_data():
    """Load or generate student performance data"""
    print("Generating student performance data...")
    df = generate_student_performance_data(n_students=500)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/student_performance.csv', index=False)
    print("✓ Generated and saved to data/student_performance.csv\n")
    
    return df

def task1_load_and_explore(df):
    """Task 1: Load and explore the dataset"""
    print("="*80)
    print("TASK 1: LOAD AND EXPLORE THE DATASET")
    print("="*80)
    
    print("\n1.1 First 10 rows:")
    print(df.head(10))
    
    print("\n1.2 Data types:")
    print(df.dtypes)
    
    print("\n1.3 Missing values:")
    print(df.isnull().sum())
    
    print("\n1.4 Summary statistics:")
    print(df.describe())
    
    return df

def task2_descriptive_analysis(df):
    """Task 2: Descriptive analysis"""
    print("\n" + "="*80)
    print("TASK 2: DESCRIPTIVE ANALYSIS")
    print("="*80)
    
    # Average marks by gender
    print("\n2.1 Average marks by gender:")
    gender_marks = df.groupby('Gender')['Marks'].mean().sort_values(ascending=False)
    for gender, avg_marks in gender_marks.items():
        print(f"{gender}: {avg_marks:.2f}")
    
    # Average marks by course
    print("\n2.2 Average marks by course:")
    course_marks = df.groupby('Course')['Marks'].mean().sort_values(ascending=False)
    for course, avg_marks in course_marks.items():
        print(f"{course}: {avg_marks:.2f}")
    
    # Correlation between Study_Hours and Marks
    print("\n2.3 Correlation between Study_Hours and Marks:")
    correlation = df['Study_Hours'].corr(df['Marks'])
    print(f"Correlation coefficient: {correlation:.4f}")
    
    if correlation > 0.7:
        print("→ Strong positive correlation")
    elif correlation > 0.4:
        print("→ Moderate positive correlation")
    else:
        print("→ Weak positive correlation")
    
    # Course with highest average marks
    print("\n2.4 Course with highest average marks:")
    best_course = course_marks.idxmax()
    print(f"✓ {best_course} with average marks: {course_marks.max():.2f}")
    
    return df

def task3_categorical_analysis(df):
    """Task 3: Categorical analysis"""
    print("\n" + "="*80)
    print("TASK 3: CATEGORICAL ANALYSIS")
    print("="*80)
    
    # Grade distribution
    print("\n3.1 Grade distribution:")
    grade_counts = df['Grade'].value_counts().sort_index()
    for grade, count in grade_counts.items():
        percentage = (count / len(df)) * 100
        print(f"Grade {grade}: {count} students ({percentage:.1f}%)")
    
    # Pass percentage per course (A-C as pass)
    print("\n3.2 Pass percentage per course:")
    pass_grades = ['A', 'B', 'C']
    
    for course in df['Course'].unique():
        course_df = df[df['Course'] == course]
        passed = course_df[course_df['Grade'].isin(pass_grades)].shape[0]
        total = course_df.shape[0]
        pass_pct = (passed / total) * 100
        print(f"{course}: {pass_pct:.1f}% ({passed}/{total} students)")
    
    return df

def task4_group_analysis(df):
    """Task 4: Group analysis"""
    print("\n" + "="*80)
    print("TASK 4: GROUP ANALYSIS")
    print("="*80)
    
    # Average attendance and marks per course
    print("\n4.1 Average attendance and marks per course:")
    course_stats = df.groupby('Course')[['Attendance', 'Marks']].mean()
    print(course_stats.round(2))
    
    # Compare male vs female average marks
    print("\n4.2 Gender comparison:")
    gender_comparison = df.groupby('Gender')[['Marks', 'Study_Hours', 'Attendance']].mean()
    print(gender_comparison.round(2))
    
    # Additional insights
    print("\n4.3 Study hours vs Performance:")
    study_bins = [0, 10, 20, 30, 50]
    study_labels = ['Low (0-10h)', 'Medium (10-20h)', 'High (20-30h)', 'Very High (30+h)']
    df['Study_Category'] = pd.cut(df['Study_Hours'], bins=study_bins, labels=study_labels)
    
    study_performance = df.groupby('Study_Category')['Marks'].mean()
    for category, avg_marks in study_performance.items():
        print(f"{category}: {avg_marks:.2f} marks")
    
    return df

def task5_visualization(df):
    """Task 5: Optional Visualization"""
    print("\n" + "="*80)
    print("TASK 5: VISUALIZATION")
    print("="*80)
    
    os.makedirs('outputs', exist_ok=True)
    
    # Plot 1: Average marks per course
    plt.figure(figsize=(10, 6))
    course_marks = df.groupby('Course')['Marks'].mean().sort_values(ascending=False)
    colors = plt.cm.viridis(np.linspace(0, 1, len(course_marks)))
    course_marks.plot(kind='bar', color=colors, edgecolor='black')
    plt.title('Average Marks per Course', fontsize=16, fontweight='bold')
    plt.xlabel('Course', fontsize=12)
    plt.ylabel('Average Marks', fontsize=12)
    plt.xticks(rotation=45)
    plt.axhline(y=df['Marks'].mean(), color='red', linestyle='--', label='Overall Average')
    plt.legend()
    plt.tight_layout()
    plt.savefig('outputs/problem2_marks_by_course.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem2_marks_by_course.png")
    plt.close()
    
    # Plot 2: Scatter plot of Study Hours vs Marks
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Study_Hours'], df['Marks'], alpha=0.6, c=df['Marks'], 
                cmap='coolwarm', s=50, edgecolors='black', linewidth=0.5)
    plt.colorbar(label='Marks')
    
    # Add trend line
    z = np.polyfit(df['Study_Hours'], df['Marks'], 1)
    p = np.poly1d(z)
    plt.plot(df['Study_Hours'], p(df['Study_Hours']), "r--", linewidth=2, label='Trend Line')
    
    plt.title('Study Hours vs Marks', fontsize=16, fontweight='bold')
    plt.xlabel('Study Hours per Week', fontsize=12)
    plt.ylabel('Marks', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('outputs/problem2_study_vs_marks.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem2_study_vs_marks.png")
    plt.close()
    
    # Plot 3: Grade distribution pie chart
    plt.figure(figsize=(8, 8))
    grade_counts = df['Grade'].value_counts().sort_index()
    colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#95a5a6']
    plt.pie(grade_counts, labels=grade_counts.index, autopct='%1.1f%%', 
            colors=colors, startangle=90, explode=[0.05]*len(grade_counts))
    plt.title('Grade Distribution', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/problem2_grade_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: outputs/problem2_grade_distribution.png")
    plt.close()
    
    print("\n✓ All visualizations completed!")

def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("UNIT 1 - PROBLEM 2: STUDENT PERFORMANCE ANALYSIS")
    print("="*80 + "\n")
    
    df = load_data()
    df = task1_load_and_explore(df)
    df = task2_descriptive_analysis(df)
    df = task3_categorical_analysis(df)
    df = task4_group_analysis(df)
    task5_visualization(df)
    
    print("\n" + "="*80)
    print("✓ PROBLEM 2 COMPLETED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    main()
