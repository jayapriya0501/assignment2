"""
Test script to verify all dependencies are installed correctly
"""

import sys

def test_imports():
    """Test if all required packages can be imported"""
    print("="*80)
    print("TESTING PACKAGE IMPORTS")
    print("="*80 + "\n")
    
    packages = [
        ('pandas', 'pd'),
        ('numpy', 'np'),
        ('matplotlib.pyplot', 'plt'),
        ('seaborn', 'sns'),
        ('sklearn', None),
        ('sklearn.linear_model', None),
        ('sklearn.model_selection', None),
        ('sklearn.preprocessing', None),
        ('sklearn.metrics', None),
        ('scipy', None),
        ('scipy.stats', None),
    ]
    
    failed = []
    
    for package, alias in packages:
        try:
            if alias:
                exec(f"import {package} as {alias}")
                print(f"✓ {package:30s} - OK")
            else:
                exec(f"import {package}")
                print(f"✓ {package:30s} - OK")
        except ImportError as e:
            print(f"✗ {package:30s} - FAILED")
            failed.append(package)
    
    print("\n" + "="*80)
    
    if failed:
        print("❌ SETUP INCOMPLETE")
        print("="*80)
        print("\nFailed packages:")
        for pkg in failed:
            print(f"  - {pkg}")
        print("\nInstall missing packages with:")
        print("  uv add pandas numpy matplotlib seaborn scikit-learn scipy")
        return False
    else:
        print("✅ ALL PACKAGES INSTALLED SUCCESSFULLY!")
        print("="*80)
        return True

def test_directories():
    """Test if required directories exist or can be created"""
    import os
    
    print("\n" + "="*80)
    print("TESTING DIRECTORY STRUCTURE")
    print("="*80 + "\n")
    
    directories = ['data', 'outputs', 'utils', 'unit1_pandas', 'unit2_regression']
    
    for directory in directories:
        if os.path.exists(directory):
            print(f"✓ {directory:20s} - EXISTS")
        else:
            try:
                os.makedirs(directory, exist_ok=True)
                print(f"✓ {directory:20s} - CREATED")
            except Exception as e:
                print(f"✗ {directory:20s} - FAILED ({e})")
                return False
    
    print("\n" + "="*80)
    print("✅ DIRECTORY STRUCTURE OK")
    print("="*80)
    return True

def test_file_structure():
    """Test if all required files exist"""
    import os
    
    print("\n" + "="*80)
    print("TESTING FILE STRUCTURE")
    print("="*80 + "\n")
    
    required_files = {
        'Unit 1 Problems': [
            'unit1_pandas/problem1_retail_sales.py',
            'unit1_pandas/problem2_student_performance.py',
            'unit1_pandas/problem3_hospital_data.py',
            'unit1_pandas/problem4_vehicle_efficiency.py',
            'unit1_pandas/problem5_app_usage.py',
        ],
        'Unit 2 Problems': [
            'unit2_regression/problem1_student_scores.py',
            'unit2_regression/problem2_house_prices_single.py',
            'unit2_regression/problem3_co2_emission.py',
            'unit2_regression/problem4_startup_profit.py',
            'unit2_regression/problem5_insurance_charges.py',
            'unit2_regression/problem6_salary_prediction.py',
            'unit2_regression/problem7_house_prices_multi.py',
            'unit2_regression/problem8_air_quality.py',
            'unit2_regression/problem9_stock_price.py',
            'unit2_regression/problem10_energy_consumption.py',
        ],
        'Utilities': [
            'utils/data_generator.py',
            'utils/regression_utils.py',
        ],
        'Documentation': [
            'README.md',
            'ASSIGNMENT_GUIDE.md',
            'QUICK_REFERENCE.md',
        ]
    }
    
    all_exist = True
    
    for category, files in required_files.items():
        print(f"\n{category}:")
        for file in files:
            if os.path.exists(file):
                print(f"  ✓ {file}")
            else:
                print(f"  ✗ {file} - MISSING")
                all_exist = False
    
    print("\n" + "="*80)
    if all_exist:
        print("✅ ALL FILES PRESENT")
    else:
        print("⚠ SOME FILES MISSING")
    print("="*80)
    
    return all_exist

def test_simple_execution():
    """Test if a simple pandas operation works"""
    print("\n" + "="*80)
    print("TESTING SIMPLE EXECUTION")
    print("="*80 + "\n")
    
    try:
        import pandas as pd
        import numpy as np
        
        # Create simple dataframe
        df = pd.DataFrame({
            'A': [1, 2, 3, 4, 5],
            'B': [10, 20, 30, 40, 50]
        })
        
        print("Created test DataFrame:")
        print(df)
        
        print("\nBasic statistics:")
        print(df.describe())
        
        print("\n" + "="*80)
        print("✅ SIMPLE EXECUTION TEST PASSED")
        print("="*80)
        return True
        
    except Exception as e:
        print(f"\n✗ Execution test failed: {e}")
        print("="*80)
        return False

def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("ADM0201 DATA SCIENCE ASSIGNMENT - SETUP VERIFICATION")
    print("="*80 + "\n")
    
    results = []
    
    # Test imports
    results.append(("Package Imports", test_imports()))
    
    # Test directories
    results.append(("Directory Structure", test_directories()))
    
    # Test file structure
    results.append(("File Structure", test_file_structure()))
    
    # Test simple execution
    results.append(("Simple Execution", test_simple_execution()))
    
    # Summary
    print("\n" + "="*80)
    print("FINAL SUMMARY")
    print("="*80 + "\n")
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {test_name}")
        if not passed:
            all_passed = False
    
    print("\n" + "="*80)
    if all_passed:
        print("🎉 SETUP COMPLETE - READY TO RUN ASSIGNMENT! 🎉")
        print("="*80)
        print("\nNext steps:")
        print("  1. Run individual problems: uv run unit1_pandas/problem1_retail_sales.py")
        print("  2. Or run all problems: uv run run_all.py")
        print("  3. Check outputs in data/ and outputs/ directories")
    else:
        print("⚠ SETUP INCOMPLETE - PLEASE FIX ISSUES ABOVE")
        print("="*80)
        print("\nTo install missing packages:")
        print("  uv add pandas numpy matplotlib seaborn scikit-learn scipy kagglehub jupyter openpyxl")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
