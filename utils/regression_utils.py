"""
Utility functions for regression analysis and evaluation metrics
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def calculate_metrics(y_true, y_pred):
    """Calculate regression evaluation metrics"""
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    
    return {
        'MSE': mse,
        'RMSE': rmse,
        'MAE': mae,
        'R2': r2
    }

def print_metrics(metrics, title="Model Evaluation Metrics"):
    """Print metrics in a formatted way"""
    print(f"\n{title}")
    print("="*60)
    print(f"Mean Squared Error (MSE):  {metrics['MSE']:.4f}")
    print(f"Root Mean Squared Error (RMSE): {metrics['RMSE']:.4f}")
    print(f"Mean Absolute Error (MAE): {metrics['MAE']:.4f}")
    print(f"R² Score: {metrics['R2']:.4f}")
    print("="*60)

def plot_regression_results(X, y, y_pred, feature_name='Feature', target_name='Target', 
                            save_path=None, title='Regression Results'):
    """Plot regression line with actual vs predicted"""
    plt.figure(figsize=(12, 5))
    
    # Plot 1: Regression line
    plt.subplot(1, 2, 1)
    plt.scatter(X, y, alpha=0.6, label='Actual', color='blue', s=50)
    plt.plot(X, y_pred, color='red', linewidth=2, label='Predicted')
    plt.xlabel(feature_name, fontsize=12)
    plt.ylabel(target_name, fontsize=12)
    plt.title(f'{title} - Regression Line', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Actual vs Predicted
    plt.subplot(1, 2, 2)
    plt.scatter(y, y_pred, alpha=0.6, color='green', s=50)
    plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', linewidth=2, label='Perfect Prediction')
    plt.xlabel(f'Actual {target_name}', fontsize=12)
    plt.ylabel(f'Predicted {target_name}', fontsize=12)
    plt.title('Actual vs Predicted', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {save_path}")
    
    plt.close()

def plot_residuals(y_true, y_pred, save_path=None):
    """Plot residual analysis"""
    residuals = y_true - y_pred
    
    plt.figure(figsize=(12, 5))
    
    # Plot 1: Residual plot
    plt.subplot(1, 2, 1)
    plt.scatter(y_pred, residuals, alpha=0.6, color='purple', s=50)
    plt.axhline(y=0, color='red', linestyle='--', linewidth=2)
    plt.xlabel('Predicted Values', fontsize=12)
    plt.ylabel('Residuals', fontsize=12)
    plt.title('Residual Plot', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Residual distribution
    plt.subplot(1, 2, 2)
    plt.hist(residuals, bins=30, edgecolor='black', alpha=0.7, color='orange')
    plt.xlabel('Residuals', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.title('Residual Distribution', fontsize=14, fontweight='bold')
    plt.axvline(x=0, color='red', linestyle='--', linewidth=2)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {save_path}")
    
    plt.close()

def plot_feature_importance(coefficients, feature_names, save_path=None):
    """Plot feature importance from regression coefficients"""
    plt.figure(figsize=(10, 6))
    
    # Sort by absolute value
    indices = np.argsort(np.abs(coefficients))[::-1]
    sorted_coef = coefficients[indices]
    sorted_names = [feature_names[i] for i in indices]
    
    colors = ['green' if c > 0 else 'red' for c in sorted_coef]
    
    plt.barh(range(len(sorted_coef)), sorted_coef, color=colors, edgecolor='black')
    plt.yticks(range(len(sorted_coef)), sorted_names)
    plt.xlabel('Coefficient Value', fontsize=12)
    plt.title('Feature Importance (Regression Coefficients)', fontsize=14, fontweight='bold')
    plt.axvline(x=0, color='black', linestyle='-', linewidth=1)
    plt.grid(True, alpha=0.3, axis='x')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {save_path}")
    
    plt.close()

class LinearRegressionFromScratch:
    """Linear Regression implementation from scratch using gradient descent"""
    
    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.learning_rate = learning_rate
        self.n_iterations = n_iterations
        self.weights = None
        self.bias = None
        self.cost_history = []
    
    def fit(self, X, y):
        """Train the model using gradient descent"""
        n_samples, n_features = X.shape
        
        # Initialize parameters
        self.weights = np.zeros(n_features)
        self.bias = 0
        
        # Gradient descent
        for i in range(self.n_iterations):
            # Predictions
            y_pred = np.dot(X, self.weights) + self.bias
            
            # Calculate gradients
            dw = (1/n_samples) * np.dot(X.T, (y_pred - y))
            db = (1/n_samples) * np.sum(y_pred - y)
            
            # Update parameters
            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db
            
            # Calculate cost (MSE)
            cost = np.mean((y_pred - y)**2)
            self.cost_history.append(cost)
        
        return self
    
    def predict(self, X):
        """Make predictions"""
        return np.dot(X, self.weights) + self.bias
    
    def plot_cost_history(self, save_path=None):
        """Plot the cost history during training"""
        plt.figure(figsize=(10, 6))
        plt.plot(self.cost_history, linewidth=2, color='blue')
        plt.xlabel('Iteration', fontsize=12)
        plt.ylabel('Cost (MSE)', fontsize=12)
        plt.title('Cost Function History', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {save_path}")
        
        plt.close()
