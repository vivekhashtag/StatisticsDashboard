"""
Visualization Helper Functions for Statistics Dashboard
"""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.figure_factory as ff
from typing import List, Optional, Dict, Any, Tuple

class StatisticalPlotter:
    """Reusable plotting functions for statistical visualizations"""
    
    # Color scheme matching the ocean theme
    COLORS = {
        'primary': '#4a90e2',
        'secondary': '#2a5298', 
        'accent': '#87ceeb',
        'success': '#4ade80',
        'warning': '#fbbf24',
        'error': '#ef4444',
        'dark_blue': '#1e3c72',
        'light_blue': '#b0e0e6'
    }
    
    @classmethod
    def create_histogram(cls, data: np.ndarray, title: str = "Distribution", 
                        bins: int = 30, show_stats: bool = True,
                        color: str = None) -> go.Figure:
        """
        Create an enhanced histogram with statistics overlay
        
        Parameters:
        - data: Data to plot
        - title: Plot title
        - bins: Number of histogram bins
        - show_stats: Whether to show mean/median lines
        - color: Bar color (uses theme default if None)
        
        Returns:
        - Plotly figure object
        """
        color = color or cls.COLORS['primary']
        
        fig = go.Figure()
        
        # Main histogram
        fig.add_trace(go.Histogram(
            x=data,
            nbinsx=bins,
            name="Distribution",
            marker_color=color,
            opacity=0.7,
            hovertemplate="<b>Range:</b> %{x}<br><b>Count:</b> %{y}<extra></extra>"
        ))
        
        if show_stats:
            mean_val = np.mean(data)
            median_val = np.median(data)
            
            # Add mean line
            fig.add_vline(
                x=mean_val, 
                line_dash="dash", 
                line_color=cls.COLORS['error'],
                annotation_text=f"Mean: {mean_val:.2f}",
                annotation_position="top"
            )
            
            # Add median line
            fig.add_vline(
                x=median_val, 
                line_dash="dot", 
                line_color=cls.COLORS['success'],
                annotation_text=f"Median: {median_val:.2f}",
                annotation_position="bottom"
            )
        
        fig.update_layout(
            title=title,
            xaxis_title="Value",
            yaxis_title="Frequency",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            showlegend=False,
            height=400
        )
        
        return fig
    
    @classmethod
    def create_box_plot(cls, data: List[np.ndarray], labels: List[str],
                       title: str = "Box Plot Comparison") -> go.Figure:
        """
        Create comparative box plots
        
        Parameters:
        - data: List of data arrays
        - labels: List of labels for each dataset
        - title: Plot title
        
        Returns:
        - Plotly figure object
        """
        fig = go.Figure()
        
        colors = [cls.COLORS['primary'], cls.COLORS['secondary'], 
                 cls.COLORS['accent'], cls.COLORS['light_blue']]
        
        for i, (dataset, label) in enumerate(zip(data, labels)):
            fig.add_trace(go.Box(
                y=dataset,
                name=label,
                marker_color=colors[i % len(colors)],
                boxmean='sd'  # Show mean and standard deviation
            ))
        
        fig.update_layout(
            title=title,
            yaxis_title="Value",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        
        return fig
    
    @classmethod
    def create_scatter_plot(cls, x: np.ndarray, y: np.ndarray, 
                           title: str = "Scatter Plot",
                           x_label: str = "X", y_label: str = "Y",
                           show_regression: bool = False,
                           color_by: np.ndarray = None,
                           color_label: str = None) -> go.Figure:
        """
        Create scatter plot with optional regression line
        
        Parameters:
        - x, y: Data arrays
        - title: Plot title
        - x_label, y_label: Axis labels
        - show_regression: Whether to show regression line
        - color_by: Array to color points by
        - color_label: Label for color scale
        
        Returns:
        - Plotly figure object
        """
        fig = go.Figure()
        
        if color_by is not None:
            # Colored scatter plot
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='markers',
                marker=dict(
                    color=color_by,
                    colorscale='Viridis',
                    colorbar=dict(title=color_label),
                    size=8,
                    line=dict(width=1, color='white')
                ),
                hovertemplate=f"<b>{x_label}:</b> %{{x}}<br><b>{y_label}:</b> %{{y}}<extra></extra>"
            ))
        else:
            # Simple scatter plot
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='markers',
                marker=dict(
                    color=cls.COLORS['primary'],
                    size=8,
                    line=dict(width=1, color='white')
                ),
                hovertemplate=f"<b>{x_label}:</b> %{{x}}<br><b>{y_label}:</b> %{{y}}<extra></extra>"
            ))
        
        if show_regression:
            # Add regression line
            from scipy import stats
            slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
            line_x = np.array([np.min(x), np.max(x)])
            line_y = slope * line_x + intercept
            
            fig.add_trace(go.Scatter(
                x=line_x, y=line_y,
                mode='lines',
                name=f'R² = {r_value**2:.3f}',
                line=dict(color=cls.COLORS['error'], width=2)
            ))
        
        fig.update_layout(
            title=title,
            xaxis_title=x_label,
            yaxis_title=y_label,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        
        return fig
    
    @classmethod
    def create_probability_plot(cls, data: np.ndarray, distribution: str = 'normal',
                               title: str = "Q-Q Plot") -> go.Figure:
        """
        Create Q-Q plot to test distribution fit
        
        Parameters:
        - data: Sample data
        - distribution: 'normal', 'uniform', 'exponential'
        - title: Plot title
        
        Returns:
        - Plotly figure object
        """
        from scipy import stats
        
        # Generate theoretical quantiles
        if distribution == 'normal':
            theoretical_q = stats.norm.ppf(np.linspace(0.01, 0.99, len(data)))
        elif distribution == 'uniform':
            theoretical_q = stats.uniform.ppf(np.linspace(0.01, 0.99, len(data)))
        elif distribution == 'exponential':
            theoretical_q = stats.expon.ppf(np.linspace(0.01, 0.99, len(data)))
        else:
            raise ValueError("Distribution must be 'normal', 'uniform', or 'exponential'")
        
        # Sample quantiles
        sample_q = np.sort(data)
        
        fig = go.Figure()
        
        # Q-Q plot points
        fig.add_trace(go.Scatter(
            x=theoretical_q,
            y=sample_q,
            mode='markers',
            name='Data',
            marker=dict(color=cls.COLORS['primary'], size=6),
            hovertemplate="<b>Theoretical:</b> %{x:.3f}<br><b>Sample:</b> %{y:.3f}<extra></extra>"
        ))
        
        # Perfect fit line
        min_val = min(np.min(theoretical_q), np.min(sample_q))
        max_val = max(np.max(theoretical_q), np.max(sample_q))
        fig.add_trace(go.Scatter(
            x=[min_val, max_val],
            y=[min_val, max_val],
            mode='lines',
            name='Perfect Fit',
            line=dict(color=cls.COLORS['error'], width=2, dash='dash')
        ))
        
        fig.update_layout(
            title=f"{title} - {distribution.title()} Distribution",
            xaxis_title=f"Theoretical {distribution.title()} Quantiles",
            yaxis_title="Sample Quantiles",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        
        return fig
    
    @classmethod
    def create_hypothesis_test_viz(cls, test_statistic: float, distribution: str,
                                  critical_values: List[float], p_value: float,
                                  title: str = "Hypothesis Test") -> go.Figure:
        """
        Visualize hypothesis test results
        
        Parameters:
        - test_statistic: Calculated test statistic
        - distribution: 't', 'z', 'chi2', 'f'
        - critical_values: List of critical values
        - p_value: P-value from test
        - title: Plot title
        
        Returns:
        - Plotly figure object
        """
        fig = go.Figure()
        
        # Generate x values for distribution curve
        if distribution == 't':
            x_range = np.linspace(-4, 4, 1000)
            y_values = stats.t.pdf(x_range, df=30)  # Assume df=30 for visualization
        elif distribution == 'z':
            x_range = np.linspace(-4, 4, 1000)
            y_values = stats.norm.pdf(x_range)
        elif distribution == 'chi2':
            x_range = np.linspace(0, 20, 1000)
            y_values = stats.chi2.pdf(x_range, df=10)  # Assume df=10
        else:
            x_range = np.linspace(-4, 4, 1000)
            y_values = stats.norm.pdf(x_range)
        
        # Plot distribution curve
        fig.add_trace(go.Scatter(
            x=x_range, y=y_values,
            fill='tonexty',
            fillcolor=f'rgba({int(cls.COLORS["primary"][1:3], 16)}, {int(cls.COLORS["primary"][3:5], 16)}, {int(cls.COLORS["primary"][5:7], 16)}, 0.1)',
            line=dict(color=cls.COLORS['primary']),
            name='Distribution'
        ))
        
        # Mark test statistic
        if distribution in ['t', 'z']:
            y_stat = stats.norm.pdf(test_statistic) if distribution == 'z' else stats.t.pdf(test_statistic, df=30)
        elif distribution == 'chi2':
            y_stat = stats.chi2.pdf(test_statistic, df=10)
        else:
            y_stat = stats.norm.pdf(test_statistic)
        
        fig.add_trace(go.Scatter(
            x=[test_statistic], y=[y_stat],
            mode='markers',
            marker=dict(color=cls.COLORS['error'], size=12, symbol='diamond'),
            name=f'Test Statistic = {test_statistic:.3f}'
        ))
        
        # Mark critical values
        for cv in critical_values:
            if distribution in ['t', 'z']:
                y_cv = stats.norm.pdf(cv) if distribution == 'z' else stats.t.pdf(cv, df=30)
            elif distribution == 'chi2':
                y_cv = stats.chi2.pdf(cv, df=10)
            else:
                y_cv = stats.norm.pdf(cv)
            
            fig.add_vline(
                x=cv, 
                line_color=cls.COLORS['warning'],
                line_dash="dash",
                annotation_text=f"Critical: {cv:.3f}"
            )
        
        fig.update_layout(
            title=f"{title}<br>p-value = {p_value:.4f}",
            xaxis_title="Test Statistic Value",
            yaxis_title="Probability Density",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        
        return fig
    
    @classmethod
    def create_correlation_heatmap(cls, correlation_matrix: np.ndarray, 
                                  labels: List[str],
                                  title: str = "Correlation Matrix") -> go.Figure:
        """
        Create correlation heatmap
        
        Parameters:
        - correlation_matrix: Square correlation matrix
        - labels: Variable names
        - title: Plot title
        
        Returns:
        - Plotly figure object
        """
        fig = go.Figure(data=go.Heatmap(
            z=correlation_matrix,
            x=labels,
            y=labels,
            colorscale='RdBu',
            zmid=0,
            text=np.round(correlation_matrix, 3),
            texttemplate="%{text}",
            textfont={"size": 12},
            hoverongaps=False,
            hovertemplate="<b>%{y}</b> vs <b>%{x}</b><br>Correlation: %{z:.3f}<extra></extra>"
        ))
        
        fig.update_layout(
            title=title,
            height=500,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        return fig
    
    @classmethod
    def create_residual_plots(cls, fitted_values: np.ndarray, residuals: np.ndarray,
                            title: str = "Residual Analysis") -> go.Figure:
        """
        Create residual plots for regression diagnostics
        
        Parameters:
        - fitted_values: Predicted values from model
        - residuals: Residuals (observed - predicted)
        - title: Plot title
        
        Returns:
        - Plotly figure with subplots
        """
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Residuals vs Fitted', 'Q-Q Plot of Residuals',
                           'Scale-Location', 'Residuals vs Leverage'),
            horizontal_spacing=0.1,
            vertical_spacing=0.15
        )
        
        # 1. Residuals vs Fitted
        fig.add_trace(
            go.Scatter(x=fitted_values, y=residuals, mode='markers',
                      marker=dict(color=cls.COLORS['primary'], size=6),
                      name='Residuals'),
            row=1, col=1
        )
        fig.add_hline(y=0, line_dash="dash", line_color="red", row=1, col=1)
        
        # 2. Q-Q Plot of residuals
        from scipy import stats
        (osm, osr), (slope, intercept, r) = stats.probplot(residuals, dist="norm")
        fig.add_trace(
            go.Scatter(x=osm, y=osr, mode='markers',
                      marker=dict(color=cls.COLORS['secondary'], size=6),
                      name='Q-Q Points'),
            row=1, col=2
        )
        fig.add_trace(
            go.Scatter(x=osm, y=slope * osm + intercept, mode='lines',
                      line=dict(color='red', dash='dash'),
                      name='Q-Q Line'),
            row=1, col=2
        )
        
        # 3. Scale-Location (sqrt of standardized residuals vs fitted)
        std_residuals = residuals / np.std(residuals)
        sqrt_std_residuals = np.sqrt(np.abs(std_residuals))
        fig.add_trace(
            go.Scatter(x=fitted_values, y=sqrt_std_residuals, mode='markers',
                      marker=dict(color=cls.COLORS['accent'], size=6),
                      name='Scale-Location'),
            row=2, col=1
        )
        
        # 4. Residuals vs Leverage (simplified - using index as proxy for leverage)
        leverage = np.arange(len(residuals)) / len(residuals)
        fig.add_trace(
            go.Scatter(x=leverage, y=residuals, mode='markers',
                      marker=dict(color=cls.COLORS['warning'], size=6),
                      name='Leverage'),
            row=2, col=2
        )
        fig.add_hline(y=0, line_dash="dash", line_color="red", row=2, col=2)
        
        fig.update_layout(
            title_text=title,
            height=600,
            showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        return fig
    
    @classmethod
    def create_distribution_comparison(cls, data: np.ndarray, 
                                     distributions: List[str] = ['normal', 'exponential', 'uniform'],
                                     title: str = "Distribution Fitting") -> go.Figure:
        """
        Compare data against theoretical distributions
        
        Parameters:
        - data: Sample data
        - distributions: List of distributions to compare
        - title: Plot title
        
        Returns:
        - Plotly figure object
        """
        from scipy import stats
        
        fig = go.Figure()
        
        # Plot histogram of actual data
        fig.add_trace(go.Histogram(
            x=data,
            histnorm='probability density',
            name='Actual Data',
            marker_color=cls.COLORS['primary'],
            opacity=0.7,
            nbinsx=30
        ))
        
        # Overlay theoretical distributions
        x_range = np.linspace(np.min(data), np.max(data), 200)
        colors = [cls.COLORS['error'], cls.COLORS['success'], cls.COLORS['warning']]
        
        for i, dist_name in enumerate(distributions):
            if dist_name == 'normal':
                params = stats.norm.fit(data)
                y_theoretical = stats.norm.pdf(x_range, *params)
            elif dist_name == 'exponential':
                params = stats.expon.fit(data, floc=0)
                y_theoretical = stats.expon.pdf(x_range, *params)
            elif dist_name == 'uniform':
                params = stats.uniform.fit(data)
                y_theoretical = stats.uniform.pdf(x_range, *params)
            else:
                continue
            
            fig.add_trace(go.Scatter(
                x=x_range, y=y_theoretical,
                mode='lines',
                name=f'{dist_name.title()} Fit',
                line=dict(color=colors[i % len(colors)], width=2)
            ))
        
        fig.update_layout(
            title=title,
            xaxis_title="Value",
            yaxis_title="Probability Density",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        
        return fig