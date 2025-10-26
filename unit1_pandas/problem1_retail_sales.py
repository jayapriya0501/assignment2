"""
Unit 1 - Problem 1: Analyzing Sales Data of a Retail Store
Dataset: Online sales data from Kaggle or synthetic data
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set style for better visualizations
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

def load_data():
    """Load sales data from Kaggle or generate synthetic data"""
    try:
        import kagglehub
        # Download latest version
        path = kagglehub.dataset_download("shreyanshverma27/online-sales-dataset-popular-marketplace-data")
        print(f"Path to dataset files: {path}")
        
        # Try to find CSV file in the downloaded path
        import glob
        csv_files = glob.glob(os.path.join(path, "*.csv"))
        if csv_files:
            df = pd.read_csv(csv_files[0])
            print(f"\n✓ Loaded Kaggle dataset: {csv_files[0]}")
            return df, "kaggle"
    except Exception as e:
        print(f"Note: Could not load Kaggle dataset ({e})")
        print("Generating synthetic sales data instead...\n")
    
    # Generate synthetic data
    from utils.data_generator import generate_sales_data
    df = generate_sales_data(n_records=1000)
    
    # Save to CSV
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/sales_data.csv', index=False)
    print("✓ Generated synthetic sales data and saved to data/sales_data.csv")
    
    return df, "synthetic"

def task1_import_and_explore(df):
    """Task 1: Import and explore the dataset"""
    print("\n" + "="*80)
    print("TASK 1: IMPORT AND EXPLORE THE DATASET")
    print("="*80)
    
    print("\n1.1 First 5 records:")
    print(df.head())
    
    print("\n1.2 Last 5 records:")
    print(df.tail())
    
    print("\n1.3 Dataset shape:")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    
    print("\n1.4 Missing/Null values:")
    print(df.isnull().sum())
    
    print("\n1.5 Dataset info:")
    print(df.info())
    
    print("\n1.6 Basic statistics:")
    print(df.describe())
    
    return df

def task2_data_cleaning(df):
    """Task 2: Data cleaning"""
    print("\n" + "="*80)
    print("TASK 2: DATA CLEANING")
    print("="*80)
    
    # Handle missing values
    print("\n2.1 Handling missing values:")
    missing_before = df.isnull().sum().sum()
    print(f"Total missing values before: {missing_before}")
    
    # Fill missing Units_Sold with median
    if 'Units_Sold' in df.columns and df['Units_Sold'].isnull().any():
        median_units = df['Units_Sold'].median()
        df['Units_Sold'].fillna(median_units, inplace=True)
        print(f"Filled missing Units_Sold with median: {median_units}")
    
    missing_after = df.isnull().sum().sum()
    print(f"Total missing values after: {missing_after}")
    
    # Convert Date column to datetime
    print("\n2.2 Converting Date column to datetime:")
    date_col = None
    for col in ['Date', 'date', 'Order Date', 'Transaction_Date']:
        if col in df.columns:
            date_col = col
            break
    
    if date_col:
        df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
        print(f"✓ Converted '{date_col}' to datetime type")
        print(f"Date range: {df[date_col].min()} to {df[date_col].max()}")
    else:
        print("No date column found, skipping date conversion")
    
    # Ensure Revenue consistency
    print("\n2.3 Checking Revenue consistency:")
    
    # Try to find relevant columns
    units_col = next((col for col in df.columns if 'units' in col.lower() or 'quantity' in col.lower()), None)
    price_col = next((col for col in df.columns if 'price' in col.lower() and 'unit' in col.lower()), None)
    revenue_col = next((col for col in df.columns if 'revenue' in col.lower() or 'amount' in col.lower() or 'total' in col.lower()), None)
    
    if units_col and price_col and revenue_col:
        df['Calculated_Revenue'] = df[units_col] * df[price_col]
        inconsistent = (abs(df[revenue_col] - df['Calculated_Revenue']) > 0.01).sum()
        print(f"Inconsistent revenue records: {inconsistent}")
        
        if inconsistent > 0:
            df[revenue_col] = df['Calculated_Revenue']
            print("✓ Corrected revenue values")
        
        df.drop('Calculated_Revenue', axis=1, inplace=True)
    else:
        print("Revenue columns not found in expected format, skipping consistency check")
    
    return df

def task3_descriptive_statistics(df):
    """Task 3: Descriptive statistics"""
    print("\n" + "="*80)
    print("TASK 3: DESCRIPTIVE STATISTICS")
    print("="*80)
    
    # Find revenue column
    revenue_col = next((col for col in df.columns if 'revenue' in col.lower() or 'amount' in col.lower() or 'total' in col.lower()), None)
    product_col = next((col for col in df.columns if 'product' in col.lower() or 'item' in col.lower()), None)
    region_col = next((col for col in df.columns if 'region' in col.lower() or 'location' in col.lower()), None)
    
    if revenue_col:
        print(f"\n3.1 Revenue statistics (using column: {revenue_col}):")
        print(f"Average revenue: ₹{df[revenue_col].mean():,.2f}")
        print(f"Minimum revenue: ₹{df[revenue_col].min():,.2f}")
        print(f"Maximum revenue: ₹{df[revenue_col].max():,.2f}")
        print(f"Median revenue: ₹{df[revenue_col].median():,.2f}")
        print(f"Std deviation: ₹{df[revenue_col].std():,.2f}")
    
    if product_col and revenue_col:
        print(f"\n3.2 Top 5 products by total sales:")
        top_products = df.groupby(product_col)[revenue_col].sum().sort_values(ascending=False).head(5)
        for idx, (product, sales) in enumerate(top_products.items(), 1):
            print(f"{idx}. {product}: ₹{sales:,.2f}")
    
    if region_col and revenue_col:
        print(f"\n3.3 Average revenue by region:")
        region_avg = df.groupby(region_col)[revenue_col].mean().sort_values(ascending=False)
        for region, avg_rev in region_avg.items():
            print(f"{region}: ₹{avg_rev:,.2f}")
        
        highest_region = region_avg.idxmax()
        print(f"\n✓ Highest average revenue region: {highest_region} (₹{region_avg.max():,.2f})")
    
    return df

def task4_group_based_summaries(df):
    """Task 4: Group-based summaries"""
    print("\n" + "="*80)
    print("TASK 4: GROUP-BASED SUMMARIES")
    print("="*80)
    
    revenue_col = next((col for col in df.columns if 'revenue' in col.lower() or 'amount' in col.lower() or 'total' in col.lower()), None)
    region_col = next((col for col in df.columns if 'region' in col.lower() or 'location' in col.lower()), None)
    store_col = next((col for col in df.columns if 'store' in col.lower() or 'shop' in col.lower()), None)
    units_col = next((col for col in df.columns if 'units' in col.lower() or 'quantity' in col.lower()), None)
    date_col = next((col for col in df.columns if 'date' in col.lower()), None)
    
    if region_col and revenue_col:
        print(f"\n4.1 Total revenue by region:")
        region_revenue = df.groupby(region_col)[revenue_col].sum().sort_values(ascending=False)
        for region, total in region_revenue.items():
            print(f"{region}: ₹{total:,.2f}")
    
    if date_col and revenue_col:
        print(f"\n4.2 Monthly sales trend:")
        df['Month'] = pd.to_datetime(df[date_col]).dt.to_period('M')
        monthly_sales = df.groupby('Month')[revenue_col].sum()
        print(monthly_sales)
    
    if store_col and units_col:
        print(f"\n4.3 Average units sold per store:")
        store_avg = df.groupby(store_col)[units_col].mean().sort_values(ascending=False)
        for store, avg_units in store_avg.items():
            print(f"{store}: {avg_units:.2f} units")
    
    return df

def task5_visualization(df):
    """Task 5: Visualization"""
    print("\n" + "="*80)
    print("TASK 5: VISUALIZATION")
    print("="*80)
    
    os.makedirs('outputs', exist_ok=True)
    
    revenue_col = next((col for col in df.columns if 'revenue' in col.lower() or 'amount' in col.lower() or 'total' in col.lower()), None)
    region_col = next((col for col in df.columns if 'region' in col.lower() or 'location' in col.lower()), None)
    date_col = next((col for col in df.columns if 'date' in col.lower()), None)
    
    # Plot 1: Total sales by region
    if region_col and revenue_col:
        plt.figure(figsize=(10, 6))
        region_sales = df.groupby(region_col)[revenue_col].sum().sort_values(ascending=False)
        region_sales.plot(kind='bar', color='steelblue', edgecolor='black')
        plt.title('Total Sales by Region', fontsize=16, fontweight='bold')
        plt.xlabel('Region', fontsize=12)
        plt.ylabel('Total Revenue (₹)', fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('outputs/problem1_sales_by_region.png', dpi=300, bbox_inches='tight')
        print("✓ Saved: outputs/problem1_sales_by_region.png")
        plt.close()
    
    # Plot 2: Monthly revenue trend
    if date_col and revenue_col:
        plt.figure(figsize=(12, 6))
        df['Month'] = pd.to_datetime(df[date_col]).dt.to_period('M')
        monthly_sales = df.groupby('Month')[revenue_col].sum()
        monthly_sales_df = monthly_sales.reset_index()
        monthly_sales_df['Month'] = monthly_sales_df['Month'].astype(str)
        
        plt.plot(monthly_sales_df['Month'], monthly_sales_df[revenue_col], 
                marker='o', linewidth=2, markersize=8, color='darkgreen')
        plt.title('Monthly Revenue Trend', fontsize=16, fontweight='bold')
        plt.xlabel('Month', fontsize=12)
        plt.ylabel('Revenue (₹)', fontsize=12)
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('outputs/problem1_monthly_trend.png', dpi=300, bbox_inches='tight')
        print("✓ Saved: outputs/problem1_monthly_trend.png")
        plt.close()
    
    print("\n✓ All visualizations completed!")

def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("UNIT 1 - PROBLEM 1: RETAIL SALES DATA ANALYSIS")
    print("="*80)
    
    # Load data
    df, source = load_data()
    
    # Execute all tasks
    df = task1_import_and_explore(df)
    df = task2_data_cleaning(df)
    df = task3_descriptive_statistics(df)
    df = task4_group_based_summaries(df)
    task5_visualization(df)
    
    print("\n" + "="*80)
    print("✓ PROBLEM 1 COMPLETED SUCCESSFULLY!")
    print("="*80)

if __name__ == "__main__":
    main()
