# ADM0201 - Data Science Using Python Assignment

## Assignment Overview
This repository contains solutions for the comprehensive Data Science assignment covering:
- **Unit 1**: Pandas Descriptive Analysis (5 Problems)
- **Unit 2**: Regression & Evaluation Metrics (10 Problems)

## Project Structure
```
assignment2/
├── unit1_pandas/           # Unit 1: Pandas problems
│   ├── problem1_retail_sales.py
│   ├── problem2_student_performance.py
│   ├── problem3_hospital_data.py
│   ├── problem4_vehicle_efficiency.py
│   └── problem5_app_usage.py
├── unit2_regression/       # Unit 2: Regression problems
│   ├── problem1_student_scores.py
│   ├── problem2_house_prices_single.py
│   ├── problem3_co2_emission.py
│   ├── problem4_startup_profit.py
│   ├── problem5_insurance_charges.py
│   ├── problem6_salary_prediction.py
│   ├── problem7_house_prices_multi.py
│   ├── problem8_air_quality.py
│   ├── problem9_stock_price.py
│   └── problem10_energy_consumption.py
├── data/                   # Dataset directory
├── outputs/                # Generated plots and results
└── utils/                  # Helper functions
```

## Setup Instructions

### 1. Install Dependencies
```bash
uv add pandas numpy matplotlib seaborn scikit-learn kagglehub jupyter openpyxl
```

### 2. Run Individual Problems
```bash
# Unit 1 Examples
uv run unit1_pandas/problem1_retail_sales.py
uv run unit1_pandas/problem2_student_performance.py

# Unit 2 Examples
uv run unit2_regression/problem1_student_scores.py
uv run unit2_regression/problem5_insurance_charges.py
```

## Unit 1: Pandas Descriptive Analysis

### Problem 1: Retail Sales Analysis
- Dataset: Online sales data from Kaggle
- Analysis: Sales trends, regional performance, product insights

### Problem 2: Student Performance
- Dataset: Synthetic student academic data
- Analysis: Performance by gender, course, correlation with study hours

### Problem 3: Hospital Patient Data
- Dataset: Synthetic hospital records
- Analysis: Treatment costs, recovery rates, department statistics

### Problem 4: Vehicle Fuel Efficiency
- Dataset: Synthetic vehicle specifications
- Analysis: Fuel efficiency factors, manufacturer comparisons

### Problem 5: Mobile App User Behavior
- Dataset: Synthetic app usage data
- Analysis: User engagement, platform comparison, revenue patterns

## Unit 2: Regression & Evaluation Metrics

### Level 1: Basic Understanding
- **Problem 1**: Student Scores Prediction (Simple Linear Regression)
- **Problem 2**: House Prices Single Feature (Simple Linear Regression)

### Level 2: Intermediate Applications
- **Problem 3**: CO₂ Emission Prediction (Multiple Linear Regression)
- **Problem 4**: Startup Profit Prediction (Multiple Linear Regression)

### Level 3: Real-World Data
- **Problem 5**: Health Insurance Charges (Real dataset)
- **Problem 6**: Salary from Experience (Simple Linear Regression)

### Level 4: Advanced
- **Problem 7**: House Prices Multiple Features (From Scratch + Ridge/Lasso)
- **Problem 8**: Air Quality Index Prediction
- **Problem 9**: Stock Price Trend Estimation
- **Problem 10**: Energy Consumption Prediction

## Key Concepts Covered

### Unit 1
- Data loading and exploration
- Handling missing values
- Descriptive statistics
- Group-based analysis
- Data visualization with matplotlib/seaborn

### Unit 2
- Linear Regression (Simple & Multiple)
- Evaluation Metrics: MSE, RMSE, MAE, R²
- Train-Test Split
- Feature Scaling
- Residual Analysis
- Ridge & Lasso Regression
- Model Assumptions

## Author
Data Science Student - ADM0201

## License
Educational Use Only
