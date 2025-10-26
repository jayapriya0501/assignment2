"""
Utility functions for generating synthetic datasets
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sales_data(n_records=1000):
    """Generate synthetic retail sales data"""
    np.random.seed(42)
    
    stores = ['Store_A', 'Store_B', 'Store_C', 'Store_D', 'Store_E']
    products = ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Smartwatch', 'Camera', 'Speaker']
    regions = ['North', 'South', 'East', 'West']
    
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(n_records)]
    
    data = {
        'Date': np.random.choice(dates, n_records),
        'Store': np.random.choice(stores, n_records),
        'Product': np.random.choice(products, n_records),
        'Units_Sold': np.random.randint(1, 50, n_records),
        'Unit_Price': np.random.uniform(500, 50000, n_records).round(2),
        'Region': np.random.choice(regions, n_records)
    }
    
    df = pd.DataFrame(data)
    df['Revenue'] = (df['Units_Sold'] * df['Unit_Price']).round(2)
    
    # Introduce some missing values
    missing_indices = np.random.choice(df.index, size=int(0.02 * len(df)), replace=False)
    df.loc[missing_indices, 'Units_Sold'] = np.nan
    
    return df

def generate_student_performance_data(n_students=500):
    """Generate synthetic student performance data"""
    np.random.seed(42)
    
    courses = ['Math', 'Science', 'English', 'History', 'Computer Science']
    genders = ['Male', 'Female']
    
    data = {
        'Student_ID': [f'STU{str(i).zfill(4)}' for i in range(1, n_students + 1)],
        'Gender': np.random.choice(genders, n_students),
        'Course': np.random.choice(courses, n_students),
        'Study_Hours': np.random.uniform(1, 40, n_students).round(1),
        'Attendance': np.random.uniform(60, 100, n_students).round(1)
    }
    
    df = pd.DataFrame(data)
    
    # Generate marks based on study hours and attendance with some noise
    df['Marks'] = (
        0.5 * df['Study_Hours'] + 
        0.3 * df['Attendance'] + 
        np.random.normal(0, 10, n_students)
    ).clip(0, 100).round(1)
    
    # Assign grades
    def assign_grade(marks):
        if marks >= 90: return 'A'
        elif marks >= 75: return 'B'
        elif marks >= 60: return 'C'
        elif marks >= 50: return 'D'
        else: return 'F'
    
    df['Grade'] = df['Marks'].apply(assign_grade)
    
    # Add some missing values
    missing_indices = np.random.choice(df.index, size=int(0.01 * len(df)), replace=False)
    df.loc[missing_indices, 'Attendance'] = np.nan
    
    return df

def generate_hospital_data(n_patients=800):
    """Generate synthetic hospital patient data"""
    np.random.seed(42)
    
    departments = ['Cardiology', 'Orthopedics', 'Neurology', 'Pediatrics', 'General Surgery']
    genders = ['Male', 'Female']
    outcomes = ['Recovered', 'Under Treatment', 'Deceased']
    
    data = {
        'Patient_ID': [f'PAT{str(i).zfill(5)}' for i in range(1, n_patients + 1)],
        'Age': np.random.randint(1, 90, n_patients),
        'Gender': np.random.choice(genders, n_patients),
        'Department': np.random.choice(departments, n_patients),
        'Length_of_Stay': np.random.randint(1, 30, n_patients),
        'Outcome': np.random.choice(outcomes, n_patients, p=[0.7, 0.2, 0.1])
    }
    
    df = pd.DataFrame(data)
    
    # Generate treatment cost based on length of stay and department
    base_cost = {'Cardiology': 50000, 'Orthopedics': 40000, 'Neurology': 55000, 
                 'Pediatrics': 30000, 'General Surgery': 35000}
    
    df['Treatment_Cost'] = df.apply(
        lambda row: base_cost[row['Department']] + 
                   row['Length_of_Stay'] * np.random.uniform(2000, 5000), 
        axis=1
    ).round(2)
    
    return df

def generate_vehicle_data(n_vehicles=400):
    """Generate synthetic vehicle fuel efficiency data"""
    np.random.seed(42)
    
    manufacturers = ['Ford', 'Toyota', 'Honda', 'BMW', 'Tesla', 'Hyundai', 'Volkswagen']
    fuel_types = ['Petrol', 'Diesel', 'Hybrid', 'Electric']
    
    data = {
        'Car_Name': [f'Model_{i}' for i in range(1, n_vehicles + 1)],
        'Manufacturer': np.random.choice(manufacturers, n_vehicles),
        'Year': np.random.randint(2015, 2024, n_vehicles),
        'Engine_Size': np.random.uniform(1.0, 5.0, n_vehicles).round(1),
        'Horsepower': np.random.randint(80, 400, n_vehicles),
        'Weight': np.random.randint(1000, 2500, n_vehicles),
        'Fuel_Type': np.random.choice(fuel_types, n_vehicles),
        'Price': np.random.uniform(500000, 5000000, n_vehicles).round(2)
    }
    
    df = pd.DataFrame(data)
    
    # Calculate mileage based on vehicle characteristics
    def calculate_mileage(row):
        base_mileage = 25
        if row['Fuel_Type'] == 'Electric':
            return np.random.uniform(100, 150)  # km per charge equivalent
        elif row['Fuel_Type'] == 'Hybrid':
            base_mileage = 30
        elif row['Fuel_Type'] == 'Diesel':
            base_mileage = 22
        else:
            base_mileage = 18
        
        # Adjust for engine size, weight, and horsepower
        mileage = base_mileage - (row['Engine_Size'] * 2) - (row['Weight'] / 500) - (row['Horsepower'] / 100)
        return max(5, mileage + np.random.normal(0, 2))
    
    df['Mileage'] = df.apply(calculate_mileage, axis=1).round(1)
    
    return df

def generate_app_usage_data(n_users=1000):
    """Generate synthetic mobile app user behavior data"""
    np.random.seed(42)
    
    regions = ['Asia', 'Europe', 'America', 'Africa']
    platforms = ['Android', 'iOS']
    genders = ['Male', 'Female', 'Other']
    
    data = {
        'User_ID': [f'USER{str(i).zfill(5)}' for i in range(1, n_users + 1)],
        'Age': np.random.randint(15, 65, n_users),
        'Gender': np.random.choice(genders, n_users),
        'Region': np.random.choice(regions, n_users),
        'Platform': np.random.choice(platforms, n_users),
        'Session_Duration': np.random.uniform(5, 120, n_users).round(1),
        'Sessions_Per_Day': np.random.uniform(1, 15, n_users).round(1),
        'Active_Days': np.random.randint(1, 31, n_users)
    }
    
    df = pd.DataFrame(data)
    
    # Generate spend based on engagement
    df['Total_Spend'] = (
        df['Session_Duration'] * 10 + 
        df['Sessions_Per_Day'] * 50 + 
        df['Active_Days'] * 30 + 
        np.random.exponential(500, n_users)
    ).round(2)
    
    # Some users don't spend
    zero_spend_indices = np.random.choice(df.index, size=int(0.3 * len(df)), replace=False)
    df.loc[zero_spend_indices, 'Total_Spend'] = 0
    
    return df

# Regression datasets
def generate_student_scores_data(n_samples=100):
    """Generate simple hours vs score data"""
    np.random.seed(42)
    hours = np.random.uniform(1, 10, n_samples)
    scores = 10 + 8 * hours + np.random.normal(0, 5, n_samples)
    scores = np.clip(scores, 0, 100)
    
    return pd.DataFrame({'Hours_Studied': hours.round(1), 'Exam_Score': scores.round(1)})

def generate_house_prices_single(n_samples=200):
    """Generate house area vs price data"""
    np.random.seed(42)
    area = np.random.uniform(500, 3000, n_samples)
    price = 500000 + 3000 * area + np.random.normal(0, 200000, n_samples)
    
    return pd.DataFrame({'Area_SqFt': area.round(0), 'Price': price.round(2)})

def generate_co2_emission_data(n_samples=300):
    """Generate car CO2 emission data"""
    np.random.seed(42)
    
    engine_size = np.random.uniform(1.0, 5.0, n_samples)
    fuel_consumption = np.random.uniform(5, 20, n_samples)
    co2_emission = 50 + 30 * engine_size + 10 * fuel_consumption + np.random.normal(0, 15, n_samples)
    
    return pd.DataFrame({
        'Engine_Size': engine_size.round(1),
        'Fuel_Consumption': fuel_consumption.round(1),
        'CO2_Emission': co2_emission.round(1)
    })

def generate_startup_profit_data(n_samples=50):
    """Generate startup profit data"""
    np.random.seed(42)
    
    rd_spend = np.random.uniform(50000, 200000, n_samples)
    admin = np.random.uniform(30000, 100000, n_samples)
    marketing = np.random.uniform(20000, 150000, n_samples)
    profit = 50000 + 0.8 * rd_spend + 0.1 * admin + 0.3 * marketing + np.random.normal(0, 10000, n_samples)
    
    return pd.DataFrame({
        'RD_Spend': rd_spend.round(2),
        'Administration': admin.round(2),
        'Marketing_Spend': marketing.round(2),
        'Profit': profit.round(2)
    })

def generate_salary_data(n_samples=100):
    """Generate salary vs experience data"""
    np.random.seed(42)
    
    experience = np.random.uniform(0, 20, n_samples)
    salary = 30000 + 5000 * experience + np.random.normal(0, 5000, n_samples)
    
    return pd.DataFrame({
        'Years_Experience': experience.round(1),
        'Salary': salary.round(2)
    })

def generate_air_quality_data(n_samples=500):
    """Generate air quality index data"""
    np.random.seed(42)
    
    data = {
        'NO2': np.random.uniform(10, 100, n_samples).round(2),
        'SO2': np.random.uniform(5, 80, n_samples).round(2),
        'PM25': np.random.uniform(10, 200, n_samples).round(2),
        'Temperature': np.random.uniform(15, 40, n_samples).round(1),
        'Humidity': np.random.uniform(30, 90, n_samples).round(1)
    }
    
    df = pd.DataFrame(data)
    df['AQI'] = (
        0.3 * df['NO2'] + 
        0.2 * df['SO2'] + 
        0.4 * df['PM25'] + 
        0.05 * df['Temperature'] + 
        0.05 * df['Humidity'] + 
        np.random.normal(0, 10, n_samples)
    ).round(1)
    
    return df

def generate_stock_price_data(n_samples=250):
    """Generate stock price data"""
    np.random.seed(42)
    
    prev_close = 100
    data = []
    
    for _ in range(n_samples):
        change = np.random.normal(0, 2)
        prev_close = max(50, prev_close + change)
        next_close = prev_close + np.random.normal(0.5, 1.5)
        data.append({'Previous_Close': prev_close, 'Next_Close': next_close})
    
    return pd.DataFrame(data)

def generate_energy_consumption_data(n_samples=400):
    """Generate energy consumption data"""
    np.random.seed(42)
    
    temperature = np.random.uniform(10, 40, n_samples)
    hour = np.random.randint(0, 24, n_samples)
    humidity = np.random.uniform(30, 90, n_samples)
    
    # Energy usage increases at extreme temperatures and peak hours
    energy = (
        50 + 
        2 * np.abs(temperature - 22) + 
        (10 if 8 <= hour <= 20 else 5) + 
        0.3 * humidity + 
        np.random.normal(0, 5, n_samples)
    )
    
    return pd.DataFrame({
        'Temperature': temperature.round(1),
        'Hour': hour,
        'Humidity': humidity.round(1),
        'Energy_Usage': energy.round(2)
    })
