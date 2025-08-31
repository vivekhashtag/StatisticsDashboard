"""
Custom Statistical Functions for Statistics Dashboard
"""
import numpy as np
import pandas as pd
from scipy import stats
from typing import Tuple, Dict, Any, List, Optional

class StatisticalAnalyzer:
    """Custom statistical analysis functions"""
    
    @staticmethod
    def descriptive_summary(data: np.ndarray) -> Dict[str, float]:
        """
        Comprehensive descriptive statistics summary
        
        Returns:
        - Dictionary with key descriptive statistics
        """
        # Calculate mode safely
        try:
            mode_result = stats.mode(data, keepdims=False)
            mode_value = mode_result[0] if hasattr(mode_result, '__len__') and len(mode_result) > 0 else mode_result
            if isinstance(mode_value, (np.ndarray, list)) and len(mode_value) > 0:
                mode_value = mode_value[0]
        except:
            mode_value = np.nan
            
        return {
            'count': len(data),
            'mean': np.mean(data),
            'median': np.median(data),
            'mode': mode_value,
            'std_dev': np.std(data, ddof=1),
            'variance': np.var(data, ddof=1),
            'min': np.min(data),
            'max': np.max(data),
            'range': np.max(data) - np.min(data),
            'q1': np.percentile(data, 25),
            'q3': np.percentile(data, 75),
            'iqr': np.percentile(data, 75) - np.percentile(data, 25),
            'skewness': stats.skew(data),
            'kurtosis': stats.kurtosis(data),
            'cv': np.std(data, ddof=1) / np.mean(data) if np.mean(data) != 0 else np.inf
        }
    
    @staticmethod
    def detect_outliers(data: np.ndarray, method: str = 'iqr') -> Tuple[np.ndarray, np.ndarray]:
        """
        Detect outliers using various methods
        
        Parameters:
        - data: Input data array
        - method: 'iqr', 'zscore', or 'modified_zscore'
        
        Returns:
        - Tuple of (outlier_indices, outlier_values)
        """
        if method == 'iqr':
            q1, q3 = np.percentile(data, [25, 75])
            iqr = q3 - q1
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr
            outlier_mask = (data < lower_bound) | (data > upper_bound)
        
        elif method == 'zscore':
            z_scores = np.abs(stats.zscore(data))
            outlier_mask = z_scores > 3
        
        elif method == 'modified_zscore':
            median = np.median(data)
            mad = np.median(np.abs(data - median))
            modified_z_scores = 0.6745 * (data - median) / mad
            outlier_mask = np.abs(modified_z_scores) > 3.5
        
        else:
            raise ValueError("Method must be 'iqr', 'zscore', or 'modified_zscore'")
        
        outlier_indices = np.where(outlier_mask)[0]
        outlier_values = data[outlier_mask]
        
        return outlier_indices, outlier_values
    
    @staticmethod
    def confidence_interval(data: np.ndarray, confidence: float = 0.95) -> Tuple[float, float]:
        """
        Calculate confidence interval for the mean
        
        Parameters:
        - data: Sample data
        - confidence: Confidence level (0-1)
        
        Returns:
        - Tuple of (lower_bound, upper_bound)
        """
        n = len(data)
        mean = np.mean(data)
        sem = stats.sem(data)  # Standard error of the mean
        
        # Use t-distribution for small samples
        if n < 30:
            t_value = stats.t.ppf((1 + confidence) / 2, n - 1)
            margin_error = t_value * sem
        else:
            z_value = stats.norm.ppf((1 + confidence) / 2)
            margin_error = z_value * sem
        
        return mean - margin_error, mean + margin_error
    
    @staticmethod
    def hypothesis_test_one_sample(data: np.ndarray, null_hypothesis: float,
                                  alternative: str = 'two-sided') -> Dict[str, Any]:
        """
        One-sample t-test
        
        Parameters:
        - data: Sample data
        - null_hypothesis: Hypothesized population mean
        - alternative: 'two-sided', 'greater', or 'less'
        
        Returns:
        - Dictionary with test results
        """
        t_stat, p_value = stats.ttest_1samp(data, null_hypothesis)
        
        # Adjust for one-sided tests
        if alternative == 'greater':
            p_value = p_value / 2 if t_stat > 0 else 1 - p_value / 2
        elif alternative == 'less':
            p_value = p_value / 2 if t_stat < 0 else 1 - p_value / 2
        
        return {
            't_statistic': t_stat,
            'p_value': p_value,
            'degrees_freedom': len(data) - 1,
            'sample_mean': np.mean(data),
            'null_hypothesis': null_hypothesis,
            'alternative': alternative,
            'significant_05': p_value < 0.05,
            'significant_01': p_value < 0.01
        }
    
    @staticmethod
    def hypothesis_test_two_sample(group1: np.ndarray, group2: np.ndarray,
                                  equal_var: bool = True) -> Dict[str, Any]:
        """
        Two-sample t-test
        
        Parameters:
        - group1, group2: Sample data for two groups
        - equal_var: Assume equal variances
        
        Returns:
        - Dictionary with test results
        """
        t_stat, p_value = stats.ttest_ind(group1, group2, equal_var=equal_var)
        
        return {
            't_statistic': t_stat,
            'p_value': p_value,
            'group1_mean': np.mean(group1),
            'group2_mean': np.mean(group2),
            'mean_difference': np.mean(group1) - np.mean(group2),
            'pooled_std': np.sqrt(((len(group1)-1)*np.var(group1, ddof=1) + 
                                 (len(group2)-1)*np.var(group2, ddof=1)) / 
                                (len(group1) + len(group2) - 2)),
            'significant_05': p_value < 0.05,
            'significant_01': p_value < 0.01
        }
    
    @staticmethod
    def chi_square_independence(contingency_table: np.ndarray) -> Dict[str, Any]:
        """
        Chi-square test of independence
        
        Parameters:
        - contingency_table: 2D array of observed frequencies
        
        Returns:
        - Dictionary with test results
        """
        chi2_stat, p_value, dof, expected = stats.chi2_contingency(contingency_table)
        
        # Cramér's V (effect size measure)
        n = np.sum(contingency_table)
        cramers_v = np.sqrt(chi2_stat / (n * (min(contingency_table.shape) - 1)))
        
        return {
            'chi2_statistic': chi2_stat,
            'p_value': p_value,
            'degrees_freedom': dof,
            'expected_frequencies': expected,
            'cramers_v': cramers_v,
            'significant_05': p_value < 0.05,
            'significant_01': p_value < 0.01
        }
    
    @staticmethod
    def correlation_analysis(x: np.ndarray, y: np.ndarray) -> Dict[str, Any]:
        """
        Comprehensive correlation analysis
        
        Parameters:
        - x, y: Two variables to correlate
        
        Returns:
        - Dictionary with correlation results
        """
        # Pearson correlation
        pearson_r, pearson_p = stats.pearsonr(x, y)
        
        # Spearman correlation (rank-based, non-parametric)
        spearman_r, spearman_p = stats.spearmanr(x, y)
        
        # Kendall's tau
        kendall_tau, kendall_p = stats.kendalltau(x, y)
        
        return {
            'pearson_r': pearson_r,
            'pearson_p_value': pearson_p,
            'spearman_r': spearman_r,
            'spearman_p_value': spearman_p,
            'kendall_tau': kendall_tau,
            'kendall_p_value': kendall_p,
            'pearson_significant': pearson_p < 0.05,
            'r_squared': pearson_r ** 2
        }
    
    @staticmethod
    def simple_linear_regression(x: np.ndarray, y: np.ndarray) -> Dict[str, Any]:
        """
        Simple linear regression analysis
        
        Parameters:
        - x: Independent variable
        - y: Dependent variable
        
        Returns:
        - Dictionary with regression results
        """
        # Calculate regression coefficients
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
        
        # Predictions and residuals
        y_pred = slope * x + intercept
        residuals = y - y_pred
        
        # Additional statistics
        n = len(x)
        rss = np.sum(residuals ** 2)  # Residual sum of squares
        tss = np.sum((y - np.mean(y)) ** 2)  # Total sum of squares
        r_squared = 1 - (rss / tss)
        
        # Standard error of residuals
        residual_std_error = np.sqrt(rss / (n - 2))
        
        return {
            'slope': slope,
            'intercept': intercept,
            'r_value': r_value,
            'r_squared': r_squared,
            'p_value': p_value,
            'std_err': std_err,
            'residual_std_error': residual_std_error,
            'predictions': y_pred,
            'residuals': residuals,
            'significant': p_value < 0.05
        }
    
    @staticmethod
    def normality_tests(data: np.ndarray) -> Dict[str, Any]:
        """
        Test for normality using multiple methods
        
        Parameters:
        - data: Sample data
        
        Returns:
        - Dictionary with normality test results
        """
        # Shapiro-Wilk test (best for small samples)
        shapiro_stat, shapiro_p = stats.shapiro(data) if len(data) <= 5000 else (np.nan, np.nan)
        
        # Kolmogorov-Smirnov test
        ks_stat, ks_p = stats.kstest(data, 'norm', args=(np.mean(data), np.std(data, ddof=1)))
        
        # Anderson-Darling test
        ad_stat, ad_critical, ad_significance = stats.anderson(data, dist='norm')
        
        # D'Agostino's normality test
        dagostino_stat, dagostino_p = stats.normaltest(data)
        
        return {
            'shapiro_statistic': shapiro_stat,
            'shapiro_p_value': shapiro_p,
            'shapiro_normal': shapiro_p > 0.05 if not np.isnan(shapiro_p) else None,
            'ks_statistic': ks_stat,
            'ks_p_value': ks_p,
            'ks_normal': ks_p > 0.05,
            'anderson_statistic': ad_stat,
            'anderson_critical_values': ad_critical,
            'dagostino_statistic': dagostino_stat,
            'dagostino_p_value': dagostino_p,
            'dagostino_normal': dagostino_p > 0.05
        }
    
    @staticmethod
    def effect_size_cohens_d(group1: np.ndarray, group2: np.ndarray) -> float:
        """
        Calculate Cohen's d effect size for two groups
        
        Parameters:
        - group1, group2: Two groups to compare
        
        Returns:
        - Cohen's d value
        """
        mean1, mean2 = np.mean(group1), np.mean(group2)
        var1, var2 = np.var(group1, ddof=1), np.var(group2, ddof=1)
        n1, n2 = len(group1), len(group2)
        
        # Pooled standard deviation
        pooled_std = np.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / (n1 + n2 - 2))
        
        cohens_d = (mean1 - mean2) / pooled_std
        return cohens_d
    
    @staticmethod
    def power_analysis_one_sample(effect_size: float, alpha: float = 0.05,
                                 power: float = 0.8) -> int:
        """
        Estimate required sample size for one-sample t-test
        
        Parameters:
        - effect_size: Expected effect size (Cohen's d)
        - alpha: Significance level
        - power: Desired statistical power
        
        Returns:
        - Required sample size
        """
        from scipy.optimize import fsolve
        
        def power_func(n):
            # Approximate power calculation
            t_critical = stats.t.ppf(1 - alpha/2, n - 1)
            ncp = effect_size * np.sqrt(n)  # Non-centrality parameter
            power_calculated = 1 - stats.t.cdf(t_critical, n - 1, ncp) + stats.t.cdf(-t_critical, n - 1, ncp)
            return power_calculated - power
        
        # Solve for sample size
        try:
            n_required = int(fsolve(power_func, 20)[0])
            return max(n_required, 3)  # Minimum sample size of 3
        except:
            return 30  # Default fallback