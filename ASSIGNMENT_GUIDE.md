# ADM0201 Data Science Assignment - Complete Guide

## 📋 Table of Contents
1. [Quick Start](#quick-start)
2. [Assignment Structure](#assignment-structure)
3. [Unit 1: Pandas Analysis](#unit-1-pandas-analysis)
4. [Unit 2: Regression & Metrics](#unit-2-regression--metrics)
5. [Running the Problems](#running-the-problems)
6. [Expected Outputs](#expected-outputs)
7. [Troubleshooting](#troubleshooting)

---

## 🚀 Quick Start

### Installation
```bash
# Install all dependencies
uv add pandas numpy matplotlib seaborn scikit-learn kagglehub jupyter openpyxl scipy
```

### Run All Problems
```bash
# Execute all 15 problems at once
uv run run_all.py
```

### Run Individual Problems
```bash
# Unit 1 examples
uv run unit1_pandas/problem1_retail_sales.py
uv run unit1_pandas/problem2_student_performance.py

# Unit 2 examples
uv run unit2_regression/problem1_student_scores.py
uv run unit2_regression/problem7_house_prices_multi.py
```

---

## 📁 Assignment Structure

```
assignment2/
├── README.md                          # Project overview
├── ASSIGNMENT_GUIDE.md               # This file
├── run_all.py                        # Master execution script
├── pyproject.toml                    # Dependencies
│
├── unit1_pandas/                     # Unit 1: Pandas Problems
│   ├── problem1_retail_sales.py      # ✓ Retail sales analysis
│   ├── problem2_student_performance.py # ✓ Student performance
│   ├── problem3_hospital_data.py     # ✓ Hospital patient data
│   ├── problem4_vehicle_efficiency.py # ✓ Vehicle fuel efficiency
│   └── problem5_app_usage.py         # ✓ Mobile app behavior
│
├── unit2_regression/                 # Unit 2: Regression Problems
│   ├── problem1_student_scores.py    # ✓ Simple linear regression
│   ├── problem2_house_prices_single.py # ✓ House prices (1 feature)
│   ├── problem3_co2_emission.py      # ✓ Multiple regression
│   ├── problem4_startup_profit.py    # ✓ Feature scaling
│   ├── problem5_insurance_charges.py # ✓ Categorical variables
│   ├── problem6_salary_prediction.py # ✓ Residual analysis
│   ├── problem7_house_prices_multi.py # ✓ From scratch + Ridge/Lasso
│   ├── problem8_air_quality.py       # ✓ Coefficient analysis
│   ├── problem9_stock_price.py       # ✓ Polynomial regression
│   └── problem10_energy_consumption.py # ✓ Assumptions testing
│
├── utils/                            # Helper modules
│   ├── data_generator.py             # Synthetic data generation
│   └── regression_utils.py           # Regression utilities
│
├── data/                             # Generated datasets (CSV)
└── outputs/                          # Visualizations (PNG)
```

---

## 📊 Unit 1: Pandas Analysis

### Problem 1: Retail Sales Data Analysis
**Dataset**: Online sales data (Kaggle or synthetic)

**Tasks**:
- Import and explore dataset
- Data cleaning (missing values, date conversion)
- Descriptive statistics (revenue analysis)
- Group-based summaries (by region, monthly trends)
- Visualizations (sales by region, monthly trends)

**Key Concepts**: Data loading, cleaning, groupby, aggregations

**Run**: `uv run unit1_pandas/problem1_retail_sales.py`

---

### Problem 2: Student Performance Dataset
**Dataset**: Synthetic student academic data

**Tasks**:
- Load and explore (10 rows, data types, missing values)
- Descriptive analysis (marks by gender/course, correlations)
- Categorical analysis (grade distribution, pass percentage)
- Group analysis (attendance and marks per course)
- Visualizations (marks by course, study hours vs marks)

**Key Concepts**: Correlation analysis, categorical data, grouping

**Run**: `uv run unit1_pandas/problem2_student_performance.py`

---

### Problem 3: Hospital Patient Data Analysis
**Dataset**: Synthetic hospital records

**Tasks**:
- Explore dataset (shape, columns, summary)
- Basic statistics (treatment costs, length of stay)
- Categorical summaries (patients per department, recovery rate)
- Group insights (cost by department, stay by outcome)
- Visualizations (outcome pie chart, cost by department)

**Key Concepts**: Healthcare analytics, outcome analysis

**Run**: `uv run unit1_pandas/problem3_hospital_data.py`

---

### Problem 4: Vehicle Fuel Efficiency Analysis
**Dataset**: Synthetic vehicle specifications

**Tasks**:
- Explore and clean data
- Descriptive analysis (mileage and price statistics)
- Relationships (correlations with mileage, best fuel type)
- Group insights (price by manufacturer, mileage by fuel)
- Visualizations (horsepower vs mileage, mileage by fuel)

**Key Concepts**: Correlation analysis, fuel efficiency factors

**Run**: `uv run unit1_pandas/problem4_vehicle_efficiency.py`

---

### Problem 5: Mobile App User Behavior Analysis
**Dataset**: Synthetic app usage data

**Tasks**:
- Load and inspect (null values, statistics)
- Descriptive analysis (session duration, correlations with spend)
- Categorical insights (users by region, spend by platform)
- Segmentation (age groups, gender-wise analysis)
- Visualizations (spend by platform, session by gender)

**Key Concepts**: User segmentation, engagement metrics

**Run**: `uv run unit1_pandas/problem5_app_usage.py`

---

## 🤖 Unit 2: Regression & Metrics

### Level 1: Basic Understanding

#### Problem 1: Predict Student Scores
**Type**: Simple Linear Regression  
**Dataset**: Hours studied vs Exam score

**Tasks**:
- Build linear regression model
- Compute MSE, RMSE, R²
- Plot regression line and residuals

**Key Metrics**: MSE, RMSE, R²

**Run**: `uv run unit2_regression/problem1_student_scores.py`

---

#### Problem 2: Predict House Prices (Single Feature)
**Type**: Simple Linear Regression  
**Dataset**: House area vs price

**Tasks**:
- Fit linear regression
- Calculate MSE
- Visualize predicted vs actual
- Discuss overfitting/underfitting

**Key Concepts**: Model fit evaluation

**Run**: `uv run unit2_regression/problem2_house_prices_single.py`

---

### Level 2: Intermediate Applications

#### Problem 3: Predict CO₂ Emission
**Type**: Multiple Linear Regression  
**Dataset**: Engine size, fuel consumption vs CO₂

**Tasks**:
- Multiple regression with 2 features
- Evaluate using MSE, MAE, R²
- Analyze feature contributions

**Key Concepts**: Multiple features, feature importance

**Run**: `uv run unit2_regression/problem3_co2_emission.py`

---

#### Problem 4: Startup Profit Prediction
**Type**: Multiple Linear Regression with Scaling  
**Dataset**: R&D, Admin, Marketing vs Profit

**Tasks**:
- Fit multiple regression
- Apply feature scaling (StandardScaler)
- Compare scaled vs unscaled models
- Visualize predictions

**Key Concepts**: Feature scaling, normalization

**Run**: `uv run unit2_regression/problem4_startup_profit.py`

---

### Level 3: Real-World Data

#### Problem 5: Health Insurance Charges
**Type**: Regression with Categorical Variables  
**Dataset**: Age, BMI, smoking, region → charges

**Tasks**:
- Handle categorical variables (encoding)
- Build linear regression
- Compare train/test MSE
- Analyze categorical impact

**Key Concepts**: Label encoding, one-hot encoding

**Run**: `uv run unit2_regression/problem5_insurance_charges.py`

---

#### Problem 6: Salary from Experience
**Type**: Simple Linear Regression with Analysis  
**Dataset**: Years of experience vs salary

**Tasks**:
- Apply simple linear regression
- Visualize regression fit
- Compute MSE and residual distribution
- Train-test split evaluation

**Key Concepts**: Residual analysis, distribution

**Run**: `uv run unit2_regression/problem6_salary_prediction.py`

---

### Level 4: Advanced

#### Problem 7: House Prices (Multiple Features)
**Type**: Advanced - From Scratch + Regularization  
**Dataset**: California Housing (8 features)

**Tasks**:
- Implement linear regression from scratch (gradient descent)
- Compare with sklearn implementation
- Apply Ridge regression (L2)
- Apply Lasso regression (L1)
- Compare all models

**Key Concepts**: Gradient descent, regularization, feature selection

**Run**: `uv run unit2_regression/problem7_house_prices_multi.py`

---

#### Problem 8: Air Quality Index
**Type**: Multiple Regression with Coefficients  
**Dataset**: NO₂, SO₂, PM2.5, temp, humidity → AQI

**Tasks**:
- Multiple linear regression
- Evaluate with MSE, RMSE, R²
- Visualize regression coefficients
- Plot residuals

**Key Concepts**: Environmental data, coefficient interpretation

**Run**: `uv run unit2_regression/problem8_air_quality.py`

---

#### Problem 9: Stock Price Trend
**Type**: Linear vs Polynomial Regression  
**Dataset**: Previous close → Next close

**Tasks**:
- Apply linear regression
- Compute MSE and interpret suitability
- Test polynomial regression (degree 2, 3)
- Compare models

**Key Concepts**: Polynomial features, model comparison

**Run**: `uv run unit2_regression/problem9_stock_price.py`

---

#### Problem 10: Energy Consumption
**Type**: Advanced - Assumptions Testing  
**Dataset**: Temperature, hour, humidity → energy usage

**Tasks**:
- Multiple regression
- Evaluate with MSE
- Visualize residuals
- Test model assumptions:
  - Linearity
  - Normality of residuals
  - Homoscedasticity
  - Multicollinearity

**Key Concepts**: Diagnostic plots, assumption validation

**Run**: `uv run unit2_regression/problem10_energy_consumption.py`

---

## 🎯 Running the Problems

### Option 1: Run All Problems
```bash
uv run run_all.py
```
This executes all 15 problems sequentially and provides a summary report.

### Option 2: Run by Unit
```bash
# Run all Unit 1 problems
uv run unit1_pandas/problem1_retail_sales.py
uv run unit1_pandas/problem2_student_performance.py
uv run unit1_pandas/problem3_hospital_data.py
uv run unit1_pandas/problem4_vehicle_efficiency.py
uv run unit1_pandas/problem5_app_usage.py

# Run all Unit 2 problems
uv run unit2_regression/problem1_student_scores.py
uv run unit2_regression/problem2_house_prices_single.py
# ... and so on
```

### Option 3: Run Individual Problems
```bash
# Run specific problem
uv run unit1_pandas/problem1_retail_sales.py
```

---

## 📈 Expected Outputs

### Console Output
Each problem prints:
- Dataset information
- Statistical analysis
- Model metrics (for Unit 2)
- Key insights and interpretations

### Generated Files

#### Data Directory (`data/`)
- `sales_data.csv`
- `student_performance.csv`
- `hospital_data.csv`
- `vehicle_data.csv`
- `app_usage.csv`
- `student_scores.csv`
- `house_prices_single.csv`
- `co2_emission.csv`
- `startup_profit.csv`
- `insurance.csv`
- `salary_experience.csv`
- `california_housing.csv`
- `air_quality.csv`
- `stock_prices.csv`
- `energy_consumption.csv`

#### Outputs Directory (`outputs/`)
Visualizations for each problem:
- Problem 1: `problem1_sales_by_region.png`, `problem1_monthly_trend.png`
- Problem 2: `problem2_marks_by_course.png`, `problem2_study_vs_marks.png`, `problem2_grade_distribution.png`
- Problem 3: `problem3_outcome_distribution.png`, `problem3_cost_by_department.png`
- Problem 4: `problem4_horsepower_vs_mileage.png`, `problem4_mileage_by_fuel.png`
- Problem 5: `problem5_spend_by_platform.png`, `problem5_session_by_gender.png`
- Problem 6: `problem6_salary_regression.png`, `problem6_residuals.png`
- Problem 7: `problem7_cost_history.png`, `problem7_model_comparison.png`
- Problem 8: `problem8_coefficients.png`, `problem8_residuals.png`
- Problem 9: `problem9_stock_comparison.png`
- Problem 10: `problem10_residuals.png`, `problem10_diagnostics.png`

---

## 🔧 Troubleshooting

### Issue: Module not found
```bash
# Solution: Install dependencies
uv add pandas numpy matplotlib seaborn scikit-learn kagglehub scipy
```

### Issue: Kaggle dataset download fails
The code automatically falls back to synthetic data generation. No action needed.

### Issue: Permission errors
```bash
# Ensure you have write permissions in the assignment2 directory
# Run from the correct directory
cd c:\Users\gowth\Downloads\assignment2
```

### Issue: Plots not showing
All plots are automatically saved to the `outputs/` directory. Check there for PNG files.

### Issue: Memory errors
If running `run_all.py` causes memory issues, run problems individually instead.

---

## 📝 Key Evaluation Metrics Reference

### Regression Metrics

**Mean Squared Error (MSE)**
- Average of squared differences between predicted and actual values
- Lower is better
- Sensitive to outliers

**Root Mean Squared Error (RMSE)**
- Square root of MSE
- Same units as target variable
- Easier to interpret than MSE

**Mean Absolute Error (MAE)**
- Average of absolute differences
- Less sensitive to outliers than MSE
- Same units as target variable

**R² Score (Coefficient of Determination)**
- Proportion of variance explained by the model
- Range: 0 to 1 (can be negative for poor models)
- 1.0 = perfect fit
- > 0.7 = good fit
- < 0.5 = poor fit

---

## 🎓 Learning Outcomes

After completing this assignment, you will understand:

### Unit 1 (Pandas)
- Data loading and exploration
- Handling missing values
- Descriptive statistics
- Group-based analysis
- Data visualization
- Real-world data analysis workflows

### Unit 2 (Regression)
- Simple and multiple linear regression
- Model evaluation metrics
- Feature scaling and encoding
- Residual analysis
- Regularization (Ridge/Lasso)
- Polynomial regression
- Model assumptions testing
- Implementation from scratch

---

## 📚 Additional Resources

- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **Scikit-learn Documentation**: https://scikit-learn.org/stable/
- **Matplotlib Gallery**: https://matplotlib.org/stable/gallery/
- **Seaborn Tutorial**: https://seaborn.pydata.org/tutorial.html

---

## ✅ Checklist

- [ ] Install all dependencies
- [ ] Run `run_all.py` successfully
- [ ] Review all console outputs
- [ ] Check all generated CSV files in `data/`
- [ ] Review all visualizations in `outputs/`
- [ ] Understand each problem's objectives
- [ ] Review model metrics and interpretations
- [ ] Complete documentation review

---

**Good luck with your assignment! 🚀**
