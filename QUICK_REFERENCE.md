# Quick Reference Guide

## 🚀 Installation & Setup
```bash
# Install dependencies
uv add pandas numpy matplotlib seaborn scikit-learn kagglehub jupyter openpyxl scipy
```

## 🏃 Running Problems

### Run Everything
```bash
uv run run_all.py
```

### Unit 1 - Pandas Problems
```bash
uv run unit1_pandas/problem1_retail_sales.py          # Retail sales analysis
uv run unit1_pandas/problem2_student_performance.py   # Student performance
uv run unit1_pandas/problem3_hospital_data.py         # Hospital data
uv run unit1_pandas/problem4_vehicle_efficiency.py    # Vehicle efficiency
uv run unit1_pandas/problem5_app_usage.py             # App usage
```

### Unit 2 - Regression Problems
```bash
# Level 1: Basic
uv run unit2_regression/problem1_student_scores.py
uv run unit2_regression/problem2_house_prices_single.py

# Level 2: Intermediate
uv run unit2_regression/problem3_co2_emission.py
uv run unit2_regression/problem4_startup_profit.py

# Level 3: Real-World
uv run unit2_regression/problem5_insurance_charges.py
uv run unit2_regression/problem6_salary_prediction.py

# Level 4: Advanced
uv run unit2_regression/problem7_house_prices_multi.py
uv run unit2_regression/problem8_air_quality.py
uv run unit2_regression/problem9_stock_price.py
uv run unit2_regression/problem10_energy_consumption.py
```

## 📊 Problem Summary

| # | Problem | Type | Key Concepts |
|---|---------|------|--------------|
| **UNIT 1: PANDAS** |
| 1 | Retail Sales | Descriptive | Data cleaning, groupby, time series |
| 2 | Student Performance | Descriptive | Correlation, categorical analysis |
| 3 | Hospital Data | Descriptive | Healthcare analytics, recovery rates |
| 4 | Vehicle Efficiency | Descriptive | Correlation, fuel analysis |
| 5 | App Usage | Descriptive | User segmentation, engagement |
| **UNIT 2: REGRESSION** |
| 1 | Student Scores | Simple LR | MSE, RMSE, R² |
| 2 | House Prices (1) | Simple LR | Overfitting/underfitting |
| 3 | CO₂ Emission | Multiple LR | Feature importance |
| 4 | Startup Profit | Multiple LR | Feature scaling |
| 5 | Insurance | Categorical | Encoding, categorical impact |
| 6 | Salary | Simple LR | Residual analysis |
| 7 | House Prices (2) | Advanced | From scratch, Ridge, Lasso |
| 8 | Air Quality | Multiple LR | Coefficient analysis |
| 9 | Stock Price | Polynomial | Linear vs polynomial |
| 10 | Energy | Advanced | Assumptions testing |

## 📈 Evaluation Metrics

### MSE (Mean Squared Error)
- Lower is better
- Penalizes large errors heavily

### RMSE (Root Mean Squared Error)
- √MSE
- Same units as target variable

### MAE (Mean Absolute Error)
- Average absolute error
- Less sensitive to outliers

### R² Score
- 0 to 1 (higher is better)
- > 0.7: Good fit
- 0.5-0.7: Moderate fit
- < 0.5: Poor fit

## 📁 Output Locations

- **Datasets**: `data/*.csv`
- **Visualizations**: `outputs/*.png`
- **Console**: Terminal output with analysis

## 🔑 Key Python Snippets

### Load Data
```python
import pandas as pd
df = pd.read_csv('data/filename.csv')
```

### Basic Analysis
```python
df.head()           # First 5 rows
df.info()           # Data types and info
df.describe()       # Statistics
df.isnull().sum()   # Missing values
```

### Groupby
```python
df.groupby('column')['value'].mean()
df.groupby(['col1', 'col2']).agg({'val': ['mean', 'sum']})
```

### Linear Regression
```python
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
```

### Metrics
```python
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
```

## 🎯 Assignment Checklist

- [ ] All dependencies installed
- [ ] Run `run_all.py` successfully
- [ ] All 15 problems completed
- [ ] Review all CSV files in `data/`
- [ ] Review all PNG files in `outputs/`
- [ ] Understand metrics and interpretations
- [ ] Document any issues or insights

## 💡 Tips

1. **Run problems individually first** to understand each one
2. **Check outputs/** for visualizations after each run
3. **Review console output** for detailed analysis
4. **Use `run_all.py`** for final submission
5. **Read ASSIGNMENT_GUIDE.md** for detailed explanations

## 🆘 Common Issues

**Import errors**: Run `uv add <package-name>`  
**Permission errors**: Check directory permissions  
**Memory errors**: Run problems individually  
**Kaggle download fails**: Code auto-generates synthetic data

## 📞 Support

For detailed explanations, see:
- `ASSIGNMENT_GUIDE.md` - Complete guide
- `README.md` - Project overview
- Problem files - Inline comments

---

**Total Problems**: 15 (5 Pandas + 10 Regression)  
**Estimated Time**: 2-3 hours for full execution  
**Difficulty**: Beginner to Advanced
