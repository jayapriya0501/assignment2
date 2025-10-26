# Getting Started - ADM0201 Assignment

## 🎯 What You Have

A complete, ready-to-run data science assignment with:
- ✅ **15 fully implemented problems** (5 Pandas + 10 Regression)
- ✅ **Synthetic data generators** (no external data dependencies)
- ✅ **Comprehensive visualizations** (automatic PNG generation)
- ✅ **Detailed documentation** (guides, references, comments)
- ✅ **Automated testing** (setup verification and full execution)

## ⚡ Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
cd c:\Users\gowth\Downloads\assignment2
uv add pandas numpy matplotlib seaborn scikit-learn scipy kagglehub jupyter openpyxl
```

### Step 2: Verify Setup
```bash
uv run test_setup.py
```
This checks if everything is installed correctly.

### Step 3: Run the Assignment
```bash
# Option A: Run all problems at once
uv run run_all.py

# Option B: Run individual problems
uv run unit1_pandas/problem1_retail_sales.py
```

## 📂 What's Inside

```
assignment2/
├── 📘 Documentation
│   ├── README.md              # Project overview
│   ├── ASSIGNMENT_GUIDE.md    # Detailed guide (READ THIS!)
│   ├── QUICK_REFERENCE.md     # Quick commands
│   └── GETTING_STARTED.md     # This file
│
├── 🐍 Python Scripts
│   ├── run_all.py             # Execute all problems
│   ├── test_setup.py          # Verify installation
│   │
│   ├── unit1_pandas/          # 5 Pandas problems
│   │   ├── problem1_retail_sales.py
│   │   ├── problem2_student_performance.py
│   │   ├── problem3_hospital_data.py
│   │   ├── problem4_vehicle_efficiency.py
│   │   └── problem5_app_usage.py
│   │
│   └── unit2_regression/      # 10 Regression problems
│       ├── problem1_student_scores.py
│       ├── problem2_house_prices_single.py
│       ├── problem3_co2_emission.py
│       ├── problem4_startup_profit.py
│       ├── problem5_insurance_charges.py
│       ├── problem6_salary_prediction.py
│       ├── problem7_house_prices_multi.py
│       ├── problem8_air_quality.py
│       ├── problem9_stock_price.py
│       └── problem10_energy_consumption.py
│
├── 🛠️ Utilities
│   ├── utils/data_generator.py      # Generate datasets
│   └── utils/regression_utils.py    # Regression helpers
│
└── 📊 Generated (after running)
    ├── data/              # CSV datasets
    └── outputs/           # PNG visualizations
```

## 🎓 Assignment Overview

### Unit 1: Pandas Descriptive Analysis (5 Problems)
Learn data exploration, cleaning, and analysis:
1. **Retail Sales** - Sales trends and regional analysis
2. **Student Performance** - Academic performance patterns
3. **Hospital Data** - Healthcare analytics
4. **Vehicle Efficiency** - Fuel efficiency factors
5. **App Usage** - User behavior analysis

### Unit 2: Regression & Evaluation Metrics (10 Problems)
Master regression techniques and model evaluation:

**Level 1 (Basic):**
1. Student Scores - Simple linear regression
2. House Prices - Single feature regression

**Level 2 (Intermediate):**
3. CO₂ Emission - Multiple regression
4. Startup Profit - Feature scaling

**Level 3 (Real-World):**
5. Insurance Charges - Categorical variables
6. Salary Prediction - Residual analysis

**Level 4 (Advanced):**
7. House Prices Multi - From scratch + Ridge/Lasso
8. Air Quality - Coefficient analysis
9. Stock Price - Polynomial regression
10. Energy Consumption - Assumptions testing

## 🚀 Running Examples

### Example 1: Run a Single Problem
```bash
uv run unit1_pandas/problem1_retail_sales.py
```

**What happens:**
- Generates synthetic retail sales data
- Performs data cleaning and analysis
- Creates visualizations
- Saves results to `data/` and `outputs/`

### Example 2: Run All Unit 1 Problems
```bash
uv run unit1_pandas/problem1_retail_sales.py
uv run unit1_pandas/problem2_student_performance.py
uv run unit1_pandas/problem3_hospital_data.py
uv run unit1_pandas/problem4_vehicle_efficiency.py
uv run unit1_pandas/problem5_app_usage.py
```

### Example 3: Run Everything
```bash
uv run run_all.py
```

**Output:**
- Executes all 15 problems sequentially
- Shows progress for each problem
- Generates summary report
- Creates all datasets and visualizations

## 📊 What You'll Get

### Console Output
Each problem prints:
```
================================================================================
UNIT 1 - PROBLEM 1: RETAIL SALES DATA ANALYSIS
================================================================================

Generating synthetic sales data...
✓ Generated and saved to data/sales_data.csv

================================================================================
TASK 1: IMPORT AND EXPLORE THE DATASET
================================================================================

First 5 records:
         Date    Store    Product  Units_Sold  Unit_Price  Region    Revenue
0  2023-05-15  Store_A     Laptop          25    45000.00   North  1125000.00
...

[Detailed analysis continues...]
```

### Generated Files

**Data Files** (`data/` directory):
- 15 CSV files with synthetic datasets
- Ready for analysis and visualization
- Can be opened in Excel or any CSV viewer

**Visualizations** (`outputs/` directory):
- 20+ PNG charts and plots
- High-resolution (300 DPI)
- Publication-ready quality

## 🎯 Learning Path

### For Beginners
1. Start with `ASSIGNMENT_GUIDE.md` - Read the full guide
2. Run `test_setup.py` - Verify installation
3. Run Unit 1 problems one by one
4. Review outputs after each problem
5. Move to Unit 2 Level 1 problems

### For Intermediate Users
1. Skim `QUICK_REFERENCE.md`
2. Run `run_all.py` to see everything
3. Focus on Unit 2 Level 3-4 problems
4. Experiment with modifying parameters

### For Advanced Users
1. Review `utils/` modules
2. Modify data generators
3. Add custom visualizations
4. Implement additional metrics

## 📚 Documentation Guide

| File | Purpose | When to Read |
|------|---------|--------------|
| **GETTING_STARTED.md** | Quick start (this file) | First |
| **QUICK_REFERENCE.md** | Commands and snippets | For quick lookup |
| **ASSIGNMENT_GUIDE.md** | Complete detailed guide | For understanding |
| **README.md** | Project overview | For context |

## 🔍 Understanding the Output

### Pandas Problems (Unit 1)
Each problem shows:
- Dataset exploration (shape, types, missing values)
- Descriptive statistics (mean, median, std)
- Group-based analysis (by category)
- Key insights and findings
- Visualizations (bar charts, line plots, pie charts)

### Regression Problems (Unit 2)
Each problem shows:
- Model building process
- Evaluation metrics (MSE, RMSE, MAE, R²)
- Model interpretation
- Visualizations (regression lines, residual plots)
- Comparisons (when applicable)

## 💡 Tips for Success

1. **Run problems individually first** - Understand each one
2. **Check the outputs/ folder** - Review visualizations
3. **Read console output carefully** - Contains key insights
4. **Modify and experiment** - Change parameters to learn
5. **Review the code** - Well-commented for learning

## 🆘 Troubleshooting

### "Module not found" error
```bash
uv add pandas numpy matplotlib seaborn scikit-learn scipy
```

### "Permission denied" error
- Check you're in the correct directory
- Ensure write permissions

### Plots not showing
- All plots are saved to `outputs/` directory
- Check there for PNG files

### Memory issues with run_all.py
- Run problems individually instead
- Close other applications

## ✅ Success Checklist

Before submitting:
- [ ] All dependencies installed (`test_setup.py` passes)
- [ ] All 15 problems run successfully
- [ ] 15 CSV files in `data/` directory
- [ ] 20+ PNG files in `outputs/` directory
- [ ] Reviewed all console outputs
- [ ] Understood key concepts
- [ ] Can explain each problem's objective

## 🎓 Key Concepts Covered

### Pandas Skills
- Data loading and exploration
- Handling missing values
- Descriptive statistics
- Group-based aggregations
- Data visualization
- Time series analysis

### Regression Skills
- Simple linear regression
- Multiple linear regression
- Feature scaling and encoding
- Model evaluation (MSE, RMSE, R²)
- Residual analysis
- Regularization (Ridge, Lasso)
- Polynomial regression
- Assumptions testing

## 📞 Need Help?

1. **Check documentation** - Start with ASSIGNMENT_GUIDE.md
2. **Review code comments** - Each file is well-documented
3. **Run test_setup.py** - Verify your environment
4. **Check error messages** - Usually self-explanatory

## 🎉 Ready to Start!

You're all set! Here's your first command:

```bash
# Verify everything is ready
uv run test_setup.py

# Run your first problem
uv run unit1_pandas/problem1_retail_sales.py

# Or run everything
uv run run_all.py
```

**Good luck with your assignment! 🚀**

---

**Estimated Time:**
- Setup: 5-10 minutes
- Running all problems: 10-15 minutes
- Reviewing outputs: 30-60 minutes
- Total: ~1-2 hours

**Difficulty Progression:**
- Unit 1: Beginner → Intermediate
- Unit 2: Beginner → Advanced
