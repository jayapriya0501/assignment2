"""
Master script to run all assignment problems
"""

import os
import sys
import importlib.util
import time

def run_script(script_path, problem_name):
    """Run a Python script and capture its execution"""
    print("\n" + "="*100)
    print(f"RUNNING: {problem_name}")
    print("="*100)
    
    start_time = time.time()
    
    try:
        # Load and execute the module
        spec = importlib.util.spec_from_file_location("module", script_path)
        module = importlib.util.module_from_spec(spec)
        sys.modules["module"] = module
        spec.loader.exec_module(module)
        
        elapsed_time = time.time() - start_time
        print(f"\n✓ {problem_name} completed in {elapsed_time:.2f} seconds")
        return True
    except Exception as e:
        elapsed_time = time.time() - start_time
        print(f"\n✗ {problem_name} failed after {elapsed_time:.2f} seconds")
        print(f"Error: {str(e)}")
        return False

def main():
    print("\n" + "="*100)
    print("ADM0201 DATA SCIENCE USING PYTHON - COMPLETE ASSIGNMENT EXECUTION")
    print("="*100)
    
    # Unit 1 problems
    unit1_problems = [
        ("unit1_pandas/problem1_retail_sales.py", "Unit 1 - Problem 1: Retail Sales Analysis"),
        ("unit1_pandas/problem2_student_performance.py", "Unit 1 - Problem 2: Student Performance"),
        ("unit1_pandas/problem3_hospital_data.py", "Unit 1 - Problem 3: Hospital Data"),
        ("unit1_pandas/problem4_vehicle_efficiency.py", "Unit 1 - Problem 4: Vehicle Efficiency"),
        ("unit1_pandas/problem5_app_usage.py", "Unit 1 - Problem 5: App Usage"),
    ]
    
    # Unit 2 problems
    unit2_problems = [
        ("unit2_regression/problem1_student_scores.py", "Unit 2 - Problem 1: Student Scores"),
        ("unit2_regression/problem2_house_prices_single.py", "Unit 2 - Problem 2: House Prices (Single)"),
        ("unit2_regression/problem3_co2_emission.py", "Unit 2 - Problem 3: CO₂ Emission"),
        ("unit2_regression/problem4_startup_profit.py", "Unit 2 - Problem 4: Startup Profit"),
        ("unit2_regression/problem5_insurance_charges.py", "Unit 2 - Problem 5: Insurance Charges"),
        ("unit2_regression/problem6_salary_prediction.py", "Unit 2 - Problem 6: Salary Prediction"),
        ("unit2_regression/problem7_house_prices_multi.py", "Unit 2 - Problem 7: House Prices (Multi)"),
        ("unit2_regression/problem8_air_quality.py", "Unit 2 - Problem 8: Air Quality"),
        ("unit2_regression/problem9_stock_price.py", "Unit 2 - Problem 9: Stock Price"),
        ("unit2_regression/problem10_energy_consumption.py", "Unit 2 - Problem 10: Energy Consumption"),
    ]
    
    all_problems = unit1_problems + unit2_problems
    results = []
    
    total_start = time.time()
    
    for script_path, problem_name in all_problems:
        success = run_script(script_path, problem_name)
        results.append((problem_name, success))
    
    total_elapsed = time.time() - total_start
    
    # Summary
    print("\n" + "="*100)
    print("EXECUTION SUMMARY")
    print("="*100)
    
    successful = sum(1 for _, success in results if success)
    total = len(results)
    
    print(f"\nTotal problems: {total}")
    print(f"Successful: {successful}")
    print(f"Failed: {total - successful}")
    print(f"Success rate: {(successful/total)*100:.1f}%")
    print(f"Total execution time: {total_elapsed:.2f} seconds ({total_elapsed/60:.1f} minutes)")
    
    print("\nDetailed Results:")
    for problem_name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"  {status} - {problem_name}")
    
    print("\n" + "="*100)
    if successful == total:
        print("🎉 ALL PROBLEMS COMPLETED SUCCESSFULLY! 🎉")
    else:
        print(f"⚠ {total - successful} problem(s) need attention")
    print("="*100)

if __name__ == "__main__":
    main()
