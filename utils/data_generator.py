"""
Data Generation Utilities for Statistics Dashboard
"""
import numpy as np
import pandas as pd
from typing import Tuple, Optional

class DataGenerator:
    """Generate sample datasets for statistics learning"""
    
    def __init__(self, seed: int = 42):
        """Initialize with random seed for reproducibility"""
        np.random.seed(seed)
    
    def generate_sales_data(self, n_months: int = 12, base_sales: float = 50000, 
                           seasonality: bool = True, trend: bool = True,
                           noise_level: float = 0.15) -> pd.DataFrame:
        """
        Generate monthly sales data with seasonality and trend
        
        Parameters:
        - n_months: Number of months to generate
        - base_sales: Base monthly sales amount
        - seasonality: Whether to include seasonal patterns
        - trend: Whether to include growth trend
        - noise_level: Level of random noise (0-1)
        
        Returns:
        - DataFrame with Date and Sales columns
        """
        dates = pd.date_range(start='2023-01-01', periods=n_months, freq='M')
        
        # Base sales
        sales = np.full(n_months, base_sales)
        
        # Add trend
        if trend:
            trend_factor = np.linspace(0, 0.3, n_months)
            sales = sales * (1 + trend_factor)
        
        # Add seasonality (higher in Q4, lower in Q1)
        if seasonality:
            seasonal_pattern = np.sin(np.linspace(0, 4*np.pi, n_months)) * 0.2
            # Boost Q4 sales
            q4_boost = np.where((dates.month >= 10), 0.25, 0)
            sales = sales * (1 + seasonal_pattern + q4_boost)
        
        # Add noise
        noise = np.random.normal(0, noise_level, n_months)
        sales = sales * (1 + noise)
        
        return pd.DataFrame({
            'Date': dates,
            'Sales': sales.round(0).astype(int),
            'Month': dates.month,
            'Quarter': dates.quarter
        })
    
    def generate_customer_data(self, n_customers: int = 1000) -> pd.DataFrame:
        """
        Generate customer satisfaction and conversion data
        
        Returns:
        - DataFrame with customer metrics
        """
        # Customer segments
        segments = ['Premium', 'Standard', 'Basic']
        segment_weights = [0.2, 0.5, 0.3]
        customer_segments = np.random.choice(segments, n_customers, p=segment_weights)
        
        # Satisfaction scores (1-10) - higher for premium customers
        satisfaction_base = {'Premium': 8.5, 'Standard': 7.0, 'Basic': 6.0}
        satisfaction_scores = []
        
        for segment in customer_segments:
            base_score = satisfaction_base[segment]
            score = np.random.normal(base_score, 1.5)
            score = np.clip(score, 1, 10)  # Ensure 1-10 range
            satisfaction_scores.append(score)
        
        # Conversion rates (correlated with satisfaction)
        conversion_prob = np.array(satisfaction_scores) / 10 * 0.6 + 0.1
        conversions = np.random.binomial(1, conversion_prob)
        
        # Purchase amounts for converted customers
        purchase_amounts = np.where(
            conversions == 1,
            np.random.lognormal(mean=4, sigma=0.8),  # Log-normal distribution
            0
        )
        
        return pd.DataFrame({
            'CustomerID': range(1, n_customers + 1),
            'Segment': customer_segments,
            'Satisfaction': np.round(satisfaction_scores, 1),
            'Converted': conversions,
            'PurchaseAmount': np.round(purchase_amounts, 2),
            'Age': np.random.normal(40, 15, n_customers).clip(18, 80).astype(int),
            'DaysActive': np.random.exponential(200, n_customers).clip(1, 1000).astype(int)
        })
    
    def generate_quality_control_data(self, n_batches: int = 50, 
                                    batch_size: int = 500) -> pd.DataFrame:
        """
        Generate manufacturing quality control data
        
        Returns:
        - DataFrame with batch quality metrics
        """
        batch_ids = [f"B{i:03d}" for i in range(1, n_batches + 1)]
        
        # Defect rates vary by batch (some batches have systematic issues)
        base_defect_rate = 0.02  # 2% baseline
        
        # Some batches have elevated defect rates (process issues)
        problem_batches = np.random.choice(n_batches, size=int(n_batches * 0.15), replace=False)
        defect_rates = np.full(n_batches, base_defect_rate)
        defect_rates[problem_batches] = np.random.uniform(0.05, 0.12, len(problem_batches))
        
        # Generate actual defect counts
        defect_counts = np.random.binomial(batch_size, defect_rates)
        
        # Production metrics
        production_times = np.random.normal(480, 30, n_batches)  # 8 hours ± 30 min
        temperatures = np.random.normal(200, 5, n_batches)  # 200°C ± 5°C
        
        return pd.DataFrame({
            'BatchID': batch_ids,
            'BatchSize': batch_size,
            'DefectCount': defect_counts,
            'DefectRate': defect_counts / batch_size,
            'ProductionTime': np.round(production_times, 1),
            'Temperature': np.round(temperatures, 1),
            'Date': pd.date_range('2023-01-01', periods=n_batches, freq='D')
        })
    
    def generate_financial_data(self, n_days: int = 252, 
                               initial_price: float = 100) -> pd.DataFrame:
        """
        Generate stock price data with realistic volatility
        
        Returns:
        - DataFrame with daily stock data
        """
        dates = pd.date_range(start='2023-01-01', periods=n_days, freq='D')
        
        # Parameters for geometric Brownian motion
        mu = 0.0008  # Daily drift (roughly 20% annual)
        sigma = 0.02  # Daily volatility (roughly 32% annual)
        
        # Generate price path
        returns = np.random.normal(mu, sigma, n_days)
        prices = [initial_price]
        
        for ret in returns:
            new_price = prices[-1] * (1 + ret)
            prices.append(new_price)
        
        prices = prices[1:]  # Remove initial price
        
        # Volume (higher volume on days with large price moves)
        volume_base = 1000000
        volatility = np.abs(returns)
        volumes = np.random.lognormal(
            np.log(volume_base) + volatility * 2, 0.3
        ).astype(int)
        
        return pd.DataFrame({
            'Date': dates,
            'Price': np.round(prices, 2),
            'Returns': np.round(returns * 100, 4),  # Percentage returns
            'Volume': volumes,
            'High': np.round(prices * (1 + np.random.uniform(0, 0.03, n_days)), 2),
            'Low': np.round(prices * (1 - np.random.uniform(0, 0.03, n_days)), 2)
        })
    
    def generate_ab_test_data(self, n_control: int = 1000, n_treatment: int = 1000,
                             control_rate: float = 0.10, lift: float = 0.15) -> pd.DataFrame:
        """
        Generate A/B test data for conversion analysis
        
        Parameters:
        - n_control: Number of control group users
        - n_treatment: Number of treatment group users  
        - control_rate: Baseline conversion rate
        - lift: Relative lift for treatment group
        
        Returns:
        - DataFrame with A/B test results
        """
        # Control group
        control_conversions = np.random.binomial(1, control_rate, n_control)
        control_data = pd.DataFrame({
            'UserID': range(1, n_control + 1),
            'Group': 'Control',
            'Converted': control_conversions
        })
        
        # Treatment group (with lift)
        treatment_rate = control_rate * (1 + lift)
        treatment_conversions = np.random.binomial(1, treatment_rate, n_treatment)
        treatment_data = pd.DataFrame({
            'UserID': range(n_control + 1, n_control + n_treatment + 1),
            'Group': 'Treatment', 
            'Converted': treatment_conversions
        })
        
        # Combine and shuffle
        ab_data = pd.concat([control_data, treatment_data], ignore_index=True)
        ab_data = ab_data.sample(frac=1).reset_index(drop=True)
        
        return ab_data
    
    def add_outliers(self, data: np.ndarray, outlier_fraction: float = 0.05,
                    outlier_strength: float = 3.0) -> np.ndarray:
        """
        Add outliers to a dataset for demonstration purposes
        
        Parameters:
        - data: Original data array
        - outlier_fraction: Fraction of data to make outliers
        - outlier_strength: How extreme the outliers should be (in std devs)
        
        Returns:
        - Data array with outliers added
        """
        data_copy = data.copy()
        n_outliers = int(len(data) * outlier_fraction)
        outlier_indices = np.random.choice(len(data), n_outliers, replace=False)
        
        data_std = np.std(data)
        data_mean = np.mean(data)
        
        # Half positive outliers, half negative
        for i, idx in enumerate(outlier_indices):
            direction = 1 if i < n_outliers // 2 else -1
            data_copy[idx] = data_mean + direction * outlier_strength * data_std
        
        return data_copy