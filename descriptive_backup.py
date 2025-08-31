import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import sys
import os

# Type checking imports for Pylance
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from utils.data_generator import DataGenerator
    from utils.statistical_functions import StatisticalAnalyzer  
    from utils.visualization_helpers import StatisticalPlotter

# Runtime imports with fallbacks
try:
    from utils import DataGenerator, StatisticalAnalyzer, StatisticalPlotter
except ImportError:
    try:
        # Alternative: direct module imports
        utils_path = os.path.join(os.path.dirname(__file__), 'utils')
        if utils_path not in sys.path:
            sys.path.insert(0, utils_path)
        
        from data_generator import DataGenerator  # type: ignore
        from statistical_functions import StatisticalAnalyzer  # type: ignore
        from visualization_helpers import StatisticalPlotter  # type: ignore
    except ImportError as e:
        print(f"Import error: {e}")
        # Define dummy classes as fallbacks
        class DataGenerator:  # type: ignore
            @staticmethod
            def generate_customer_data(n): 
                return pd.DataFrame({'Satisfaction': np.random.normal(7, 1.5, n)})
        
        class StatisticalAnalyzer:  # type: ignore
            @staticmethod
            def descriptive_summary(data): 
                return {'mean': np.mean(data), 'std_dev': np.std(data)}
        
        class StatisticalPlotter:  # type: ignore
            @staticmethod
            def create_histogram(data, title="", bins=20, show_stats=False): 
                return go.Figure(data=[go.Histogram(x=data)])

def show_descriptive_page():
    """
    Display the Descriptive Statistics page content.
    This function is called from app.py when user navigates to this module.
        """
        # Custom CSS matching main theme (only for elements specific to this page)
        st.markdown("""
    <style>
        .main-header {
            text-align: center;
            padding: 1rem 0;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #4a90e2 100%);
            border-radius: 15px;
            margin-bottom: 1.5rem;
            color: white;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
    
        .main-header h1 {
            font-size: 2.2rem;
            margin-bottom: 0.5rem;
        }
    
        .main-header p {
            font-size: 1.1rem;
            opacity: 0.9;
        }
    
        .bridge-card {
            background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%);
            border-radius: 15px;
            padding: 1.2rem;
            margin: 0.8rem 0;
            border-left: 5px solid #4a90e2;
            backdrop-filter: blur(10px);
            box-shadow: 0 4px 16px rgba(0,0,0,0.1);
        }
    
        .bridge-card h3 {
            color: #4a90e2;
            font-size: 1.1rem;
            margin-bottom: 0.6rem;
        }
    
        .bridge-card p {
            font-size: 0.9rem;
            line-height: 1.5;
        }
    
        .topic-card {
            background: rgba(74, 144, 226, 0.1);
            border-radius: 10px;
            padding: 1rem;
            margin: 0.8rem 0;
            border: 1px solid rgba(74, 144, 226, 0.3);
            transition: transform 0.3s ease;
        }
    
        .topic-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.15);
        }
    
        .topic-card h4 {
            font-size: 1.1rem;
            margin-bottom: 0.5rem;
            color: #4a90e2;
        }
    
        .topic-card p {
            font-size: 0.95rem;
            line-height: 1.4;
        }
    
        div[data-testid="stSidebar"] {
            display: none;
        }
    </style>
        """, unsafe_allow_html=True)
    
        # Header
        st.markdown("""
    <div class="main-header">
        <h1>📊 Descriptive Statistics</h1>
        <p>Summarizing and Understanding Your Data</p>
    </div>
    """, unsafe_allow_html=True)

    # Navigation handled by main app

    st.markdown("---")

    # Bridge from Mathematics
    st.markdown("""
    <div class="bridge-card">
        <h3>🔗 From Mathematics to Descriptive Statistics</h3>
        <p><strong>Mathematics Foundation:</strong> You've learned to work with functions, calculate derivatives, and solve equations with precise answers.</p>
        <p><strong>Statistics Bridge:</strong> Now we apply mathematical tools to <em>real, messy data</em> to extract insights. Instead of f(x) = 2x + 3, we're finding patterns in customer behavior, sales trends, and business metrics.</p>
        <p><strong>Key Shift:</strong> From "What is the exact answer?" to "What story does this data tell?"</p>
    </div>
    """, unsafe_allow_html=True)

    # Module Overview
    st.markdown("#### 🎯 What You'll Master in This Module")

    tabs = st.tabs(["📊 Data Understanding", "📈 Central Tendency", "📉 Variability", "🔍 Distribution Analysis"])

    with tabs[0]:
        st.markdown("#### 🔍 Understanding Your Data: The Foundation of All Analysis")
    
        st.markdown("""
        **Why Data Understanding Matters:**
    
        Imagine you're a detective at a crime scene. Before you can solve the case, you need to understand what evidence you have, what's reliable, and what might be misleading. Data analysis works the same way - before you can extract insights, you must understand your data thoroughly.
        """)
    
        st.markdown("##### 📊 Types of Data: The Building Blocks")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>🏷️ Categorical Data</h4>
                <p><strong>What it is:</strong> Data that represents categories or groups</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Customer segments (Premium, Standard, Basic)</li>
                    <li>Product colors (Red, Blue, Green)</li>
                    <li>Survey responses (Satisfied, Neutral, Unsatisfied)</li>
                    <li>Department names (Sales, Marketing, HR)</li>
                </ul>
                <p><strong>Key point:</strong> You can't do math with categories - you can't add "Red + Blue"!</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🔢 Numerical Data</h4>
                <p><strong>What it is:</strong> Data that represents measurable quantities</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Sales revenue ($45,000)</li>
                    <li>Customer age (35 years)</li>
                    <li>Product ratings (4.2 out of 5)</li>
                    <li>Website visitors (2,847)</li>
                </ul>
                <p><strong>Key point:</strong> You can perform mathematical operations - averages, sums, etc.</p>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("##### 🎯 Discrete vs Continuous: The Granularity Difference")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            **🎲 Discrete Data:**
            - Can only take specific values (usually whole numbers)
            - You can count them
            - Examples: Number of customers (1, 2, 3...), Number of defects, Survey ratings (1-5)
            - **Think:** "Countable steps on a ladder"
            """)
    
        with col2:
            st.markdown("""
            **📏 Continuous Data:**
            - Can take any value within a range
            - You measure them
            - Examples: Temperature (98.6°F), Sales revenue ($45,234.67), Time (2.5 hours)
            - **Think:** "Smooth sliding on a ramp"
            """)
    
        st.markdown("##### 🔍 Data Quality: The Truth Detective")
    
        with st.container():
            st.markdown("""
            **🚨 Common Data Quality Issues**
        
            **1. Missing Values:** Some data points are blank or unknown
            - *Example:* Customer age is missing for 20% of records
            - *Impact:* Can skew your analysis if not handled properly  
            - *Solutions:* Remove, replace with average, or use advanced imputation
        
            **2. Outliers:** Data points that are extremely different from others
            - *Example:* Most salaries are $40K-$80K, but one person earns $500K
            - *Impact:* Can drastically change your average and conclusions
            - *Solutions:* Investigate, remove if error, or use median instead of mean
        
            **3. Inconsistencies:** Same information recorded differently
            - *Example:* City names: "NYC", "New York City", "New York, NY"
            - *Impact:* Creates artificial categories, splits your data
            - *Solutions:* Standardize formats, create mapping rules
            """)
    
        st.markdown("##### 💼 Business Context: What Does This Data Really Mean?")
    
        st.info("""
        **🎯 Always Ask These Questions:**
    
        1. **What does each column represent?** Is "Revenue" gross or net? Monthly or annual?
        2. **How was this data collected?** Survey? Automatic system? Manual entry?
        3. **When was it collected?** Is it current? Does it include seasonal effects?
        4. **Who collected it?** Different teams might have different standards
        5. **What's the business significance?** Why does this data matter for decisions?
    
        **Remember:** Numbers without context are just numbers. Understanding the business story behind your data is what transforms statistics into insights!
        """)

    with tabs[1]:
        st.markdown("#### 🎯 Central Tendency: Finding the 'Typical' Value")
    
        st.markdown("""
        **The Big Question: What's Normal?**
    
        Imagine you're a manager wanting to understand your team's performance. You have 10 employees with different sales numbers. Instead of memorizing all 10 numbers, you want ONE number that represents the "typical" performance. That's what central tendency measures do - they summarize your entire dataset into a single representative value.
        """)
    
        st.markdown("##### 🧮 The Three Champions of Central Tendency")
    
        # Mean Section
        st.markdown("**1️⃣ The Mean (Average): The Mathematical Center**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>📊 What is the Mean?</h4>
                <p><strong>Simple Definition:</strong> Add all values and divide by how many you have</p>
                <p><strong>Formula:</strong> Mean = (Sum of all values) ÷ (Number of values)</p>
                <p><strong>Example:</strong> Sales = [100, 200, 300, 400, 500]</p>
                <p>Mean = (100+200+300+400+500) ÷ 5 = 1500 ÷ 5 = 300</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>⚖️ When to Use the Mean</h4>
                <p><strong>✅ Best for:</strong></p>
                <ul>
                    <li>Symmetric data (no extreme outliers)</li>
                    <li>When you want to consider every data point</li>
                    <li>Mathematical calculations and further analysis</li>
                </ul>
                <p><strong>⚠️ Be careful when:</strong></p>
                <ul>
                    <li>Data has extreme outliers (billionaire in salary data)</li>
                    <li>Data is highly skewed</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        # Real-world example for Mean
        st.markdown("""
        **🏢 Real Business Example - Mean:**
        Your company's monthly sales: $45K, $52K, $48K, $51K, $49K
        Mean = ($45K + $52K + $48K + $51K + $49K) ÷ 5 = $49K
        **Business Insight:** "On average, we sell $49,000 per month"
        """)
    
        st.markdown("---")
    
        # Median Section
        st.markdown("**2️⃣ The Median: The Middle Ground**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>🎖️ What is the Median?</h4>
                <p><strong>Simple Definition:</strong> The middle value when all data is arranged in order</p>
                <p><strong>How to find it:</strong></p>
                <ol>
                    <li>Sort all values from smallest to largest</li>
                    <li>Find the middle value</li>
                    <li>If even number of values, average the two middle ones</li>
                </ol>
                <p><strong>Example:</strong> [100, 200, 300, 400, 500] → Median = 300</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🛡️ When to Use the Median</h4>
                <p><strong>✅ Best for:</strong></p>
                <ul>
                    <li>Data with outliers (it ignores extreme values)</li>
                    <li>Skewed data (income, house prices)</li>
                    <li>When you want the "middle ground"</li>
                </ul>
                <p><strong>💡 Key Advantage:</strong></p>
                <ul>
                    <li>Not affected by extreme values</li>
                    <li>Better represents "typical" when data is skewed</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        # Real-world example for Median
        st.markdown("""
        **🏠 Real Business Example - Median:**
        Employee salaries: $40K, $42K, $45K, $48K, $250K (CEO)
        Mean = $85K (misleading due to CEO's salary!)
        Median = $45K (better represents typical employee salary)
        **Business Insight:** "The typical employee earns $45,000, not $85,000"
        """)
    
        st.markdown("---")
    
        # Mode Section
        st.markdown("**3️⃣ The Mode: The Most Popular**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>🏆 What is the Mode?</h4>
                <p><strong>Simple Definition:</strong> The value that appears most frequently in your data</p>
                <p><strong>How to find it:</strong> Count how often each value appears, pick the highest count</p>
                <p><strong>Example:</strong> [Red, Blue, Red, Green, Red, Blue, Red]</p>
                <p>Mode = Red (appears 4 times)</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🎯 When to Use the Mode</h4>
                <p><strong>✅ Perfect for:</strong></p>
                <ul>
                    <li>Categorical data (colors, brands, departments)</li>
                    <li>Finding the most common value</li>
                    <li>Business questions like "What's our best-selling product?"</li>
                </ul>
                <p><strong>📝 Note:</strong></p>
                <ul>
                    <li>For continuous numerical data, mode may not be meaningful</li>
                    <li>Some datasets may have multiple modes or no clear mode</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        # Real-world example for Mode
        st.markdown("""
        **🛍️ Real Business Example - Mode:**
        Customer purchases: [Laptop, Phone, Phone, Tablet, Phone, Laptop, Phone]
        Mode = Phone (appears 4 times)
        **Business Insight:** "Phone is our most popular product category"
        """)
    
        st.markdown("##### 🤔 Which Measure Should You Choose?")
    
        with st.container():
            st.markdown("""
            **🎯 Decision Framework**
        
            **Use Mean when:** Data is symmetric, no extreme outliers, you need mathematical precision
        
            **Use Median when:** Data has outliers, income/price data, you want the "typical" middle value
        
            **Use Mode when:** Categorical data, finding most popular/common item
        
            **💡 Pro Tip:** For a complete picture, calculate all three! If mean ≈ median, your data is symmetric. If they're very different, investigate why.
            """)

    with tabs[2]:
        st.markdown("#### 📏 Variability: Understanding the Spread of Your Data")
    
        st.markdown("""
        **Why Variability Matters More Than You Think:**
    
        Imagine two restaurants. Both have an average wait time of 20 minutes. But Restaurant A's wait times are always 18-22 minutes, while Restaurant B's range from 5-35 minutes. Which would you choose? The average is the same, but the variability tells a completely different story about customer experience!
    
        **Variability measures help you understand:**
        - How consistent your processes are
        - The reliability of your predictions
        - The risk involved in decisions
        """)
    
        st.markdown("##### 📐 The Four Key Measures of Spread")
    
        # Range Section
        st.markdown("**1️⃣ Range: The Simplest Spread Measure**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>📏 What is Range?</h4>
                <p><strong>Simple Definition:</strong> The difference between the highest and lowest values</p>
                <p><strong>Formula:</strong> Range = Maximum - Minimum</p>
                <p><strong>Example:</strong> Test scores: [65, 72, 78, 85, 92]</p>
                <p>Range = 92 - 65 = 27 points</p>
                <p><strong>Interpretation:</strong> "Test scores vary by 27 points"</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>⚡ Range: Quick but Limited</h4>
                <p><strong>✅ Advantages:</strong></p>
                <ul>
                    <li>Extremely easy to calculate and understand</li>
                    <li>Gives immediate sense of data spread</li>
                    <li>Good for quick initial assessment</li>
                </ul>
                <p><strong>⚠️ Limitations:</strong></p>
                <ul>
                    <li>Heavily influenced by outliers</li>
                    <li>Doesn't tell you about the distribution in between</li>
                    <li>Can be misleading with extreme values</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("---")
    
        # Standard Deviation Section
        st.markdown("**2️⃣ Standard Deviation: The Gold Standard**")
    
        st.markdown("""
        **Think of Standard Deviation as:** "On average, how far away are data points from the mean?"
    
        **Simple Analogy:** Imagine you're throwing darts at a dartboard (the mean). Standard deviation tells you how scattered your throws are around the bullseye.
        """)
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>🎯 Understanding Standard Deviation</h4>
                <p><strong>What it measures:</strong> Average distance of data points from the mean</p>
                <p><strong>Simple Process:</strong></p>
                <ol>
                    <li>Calculate how far each point is from the mean</li>
                    <li>Square these distances (to avoid negatives)</li>
                    <li>Average these squared distances (= variance)</li>
                    <li>Take the square root (= standard deviation)</li>
                </ol>
                <p><strong>Result:</strong> A number in the same units as your data</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🏆 Why Standard Deviation Rocks</h4>
                <p><strong>✅ Key Advantages:</strong></p>
                <ul>
                    <li>Uses all data points (not just min/max)</li>
                    <li>Same units as your original data</li>
                    <li>Foundation for many statistical tests</li>
                    <li>Follows the famous "68-95-99.7 rule"</li>
                </ul>
                <p><strong>📊 The 68-95-99.7 Rule:</strong></p>
                <ul>
                    <li>68% of data within 1 std dev of mean</li>
                    <li>95% within 2 std devs</li>
                    <li>99.7% within 3 std devs</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        # Real-world example for Standard Deviation
        st.markdown("""
        **📈 Real Business Example - Standard Deviation:**
        Two investment funds both average 8% annual return:
        - Fund A: Standard deviation = 2% (returns typically 6%-10%)
        - Fund B: Standard deviation = 8% (returns typically 0%-16%)
    
        **Business Insight:** Fund A is much more predictable and less risky, even though both have the same average return.
        """)
    
        st.markdown("---")
    
        # Variance Section
        st.markdown("**3️⃣ Variance: Standard Deviation's Mathematical Cousin**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>🔢 What is Variance?</h4>
                <p><strong>Simple Definition:</strong> Standard deviation squared</p>
                <p><strong>Formula:</strong> Variance = (Standard Deviation)²</p>
                <p><strong>Why squared?</strong> It's part of the mathematical calculation process</p>
                <p><strong>Unit problem:</strong> If your data is in dollars, variance is in "dollars squared" - not intuitive!</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🤔 When to Use Variance</h4>
                <p><strong>✅ Useful for:</strong></p>
                <ul>
                    <li>Mathematical calculations and statistical tests</li>
                    <li>Comparing relative variability</li>
                    <li>Advanced statistical analysis</li>
                </ul>
                <p><strong>💭 For interpretation:</strong></p>
                <ul>
                    <li>Stick with standard deviation for business communication</li>
                    <li>Variance is more of a "behind-the-scenes" calculation tool</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("---")
    
        # IQR and Coefficient of Variation Section
        st.markdown("**4️⃣ Advanced Spread Measures**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>📦 Interquartile Range (IQR)</h4>
                <p><strong>What it measures:</strong> The range of the middle 50% of your data</p>
                <p><strong>How to calculate:</strong></p>
                <ol>
                    <li>Find Q1 (25th percentile) and Q3 (75th percentile)</li>
                    <li>IQR = Q3 - Q1</li>
                </ol>
                <p><strong>🛡️ Key advantage:</strong> Not affected by outliers</p>
                <p><strong>💼 Business use:</strong> "The middle 50% of our customers spend between $25-$75"</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>⚖️ Coefficient of Variation (CV)</h4>
                <p><strong>What it measures:</strong> Relative variability (compares spread to mean)</p>
                <p><strong>Formula:</strong> CV = Standard Deviation ÷ Mean</p>
                <p><strong>🎯 Perfect for comparing:</strong></p>
                <ul>
                    <li>Datasets with different units</li>
                    <li>Datasets with very different means</li>
                </ul>
                <p><strong>💡 Example:</strong> Compare variability of $1000 salaries (CV=0.1) vs $100,000 salaries (CV=0.2)</p>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("##### 🎯 Choosing the Right Variability Measure")
    
        with st.container():
            st.markdown("""
            **📋 Decision Guide**
        
            **Use Range when:** You need a quick, simple measure and don't have outliers
        
            **Use Standard Deviation when:** You want the most comprehensive and interpretable measure
        
            **Use IQR when:** Your data has outliers or you want to focus on the "typical" range
        
            **Use Coefficient of Variation when:** Comparing datasets with different scales or units
        
            **🔥 Pro Tip:** High variability = Higher risk but potentially higher reward. Low variability = More predictable and stable.
            """)

    with tabs[3]:
        st.markdown("#### 📊 Distribution Analysis: The Shape of Your Data")
    
        st.markdown("""
        **Why Distribution Shape Matters:**
    
        Imagine looking at a mountain from different angles. From one side it might look like a gentle slope, from another it might show steep cliffs. Your data has a "shape" too, and understanding this shape helps you choose the right analysis methods and make better business decisions.
    
        **Distribution analysis helps you understand:**
        - Are your customers mostly young or old, or evenly spread across ages?
        - Do most products sell poorly with a few blockbusters, or is performance evenly distributed?
        - Should you use mean or median for your analysis?
        """)
    
        st.markdown("##### 📈 Visualization Tools: Seeing Your Data's Shape")
    
        # Histograms Section
        st.markdown("**1️⃣ Histograms: The Foundation of Distribution Analysis**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>📊 What is a Histogram?</h4>
                <p><strong>Simple Definition:</strong> A bar chart that shows how frequently different values occur in your data</p>
                <p><strong>How it works:</strong></p>
                <ol>
                    <li>Divide data range into "bins" (like age groups 20-30, 30-40)</li>
                    <li>Count how many data points fall in each bin</li>
                    <li>Draw bars whose height = count in each bin</li>
                </ol>
                <p><strong>What you see:</strong> The overall "shape" of your data distribution</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🔍 Reading Histogram Shapes</h4>
                <p><strong>🔔 Bell-shaped (Normal):</strong> Most common, symmetric, predictable</p>
                <p><strong>⬅️ Left-skewed:</strong> Long tail on the left, most data on the right</p>
                <p><strong>➡️ Right-skewed:</strong> Long tail on the right, most data on the left</p>
                <p><strong>📱 Uniform:</strong> All values occur about equally often</p>
                <p><strong>🏔️ Bimodal:</strong> Two distinct peaks (maybe two customer segments?)</p>
            </div>
            """, unsafe_allow_html=True)
    
        # Real-world histogram examples
        st.markdown("""
        **🏢 Real Business Examples:**
        - **Employee salaries:** Usually right-skewed (most earn moderate amounts, few earn very high)
        - **Customer ages:** Might be bimodal (young adults + middle-aged)
        - **Product ratings:** Often left-skewed (most products rated highly, few rated poorly)
        - **Website load times:** Usually right-skewed (most fast, some very slow)
        """)
    
        st.markdown("---")
    
        # Box Plots Section
        st.markdown("**2️⃣ Box Plots: The Five-Number Summary**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>📦 Anatomy of a Box Plot</h4>
                <p><strong>What it shows:</strong> Five key numbers in one compact visualization</p>
                <p><strong>The Five Numbers:</strong></p>
                <ol>
                    <li><strong>Minimum:</strong> Smallest value (bottom whisker)</li>
                    <li><strong>Q1 (25th percentile):</strong> Bottom of the box</li>
                    <li><strong>Median (50th percentile):</strong> Line inside the box</li>
                    <li><strong>Q3 (75th percentile):</strong> Top of the box</li>
                    <li><strong>Maximum:</strong> Largest value (top whisker)</li>
                </ol>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🎯 Box Plot Benefits</h4>
                <p><strong>✅ Perfect for:</strong></p>
                <ul>
                    <li>Comparing multiple groups side-by-side</li>
                    <li>Quickly spotting outliers (dots beyond whiskers)</li>
                    <li>Understanding data spread at a glance</li>
                    <li>Seeing if data is symmetric or skewed</li>
                </ul>
                <p><strong>💡 Quick interpretation:</strong> If median line is in center of box = symmetric data</p>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("---")
    
        # Skewness Section
        st.markdown("**3️⃣ Skewness: Measuring Asymmetry**")
    
        st.markdown("""
        **Think of Skewness as:** "Which direction does your data lean?"
    
        Imagine a see-saw with all your data points as people sitting on it. Skewness tells you which side is heavier.
        """)
    
        col1, col2, col3 = st.columns([1, 1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>⬅️ Left Skewed (Negative)</h4>
                <p><strong>Shape:</strong> Long tail extends to the left</p>
                <p><strong>Mean vs Median:</strong> Mean < Median</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Test scores (most high, few very low)</li>
                    <li>Product ratings</li>
                    <li>Age at retirement</li>
                </ul>
                <p><strong>Skewness value:</strong> Less than 0</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>🔔 Symmetric (No Skew)</h4>
                <p><strong>Shape:</strong> Balanced on both sides</p>
                <p><strong>Mean vs Median:</strong> Mean ≈ Median</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Heights of adults</li>
                    <li>IQ scores</li>
                    <li>Manufacturing measurements</li>
                </ul>
                <p><strong>Skewness value:</strong> Close to 0</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col3:
            st.markdown("""
            <div class="topic-card">
                <h4>➡️ Right Skewed (Positive)</h4>
                <p><strong>Shape:</strong> Long tail extends to the right</p>
                <p><strong>Mean vs Median:</strong> Mean > Median</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li>Income distribution</li>
                    <li>House prices</li>
                    <li>Website response times</li>
                </ul>
                <p><strong>Skewness value:</strong> Greater than 0</p>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("---")
    
        # Kurtosis Section
        st.markdown("**4️⃣ Kurtosis: Measuring Tail Thickness**")
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("""
            <div class="topic-card">
                <h4>🏔️ What is Kurtosis?</h4>
                <p><strong>Simple Definition:</strong> How "peaked" or "flat" your distribution is</p>
                <p><strong>Focus on tails:</strong> How much of your data is in the extreme ends?</p>
                <p><strong>Three types:</strong></p>
                <ul>
                    <li><strong>High kurtosis:</strong> Sharp peak, heavy tails (more extreme values)</li>
                    <li><strong>Normal kurtosis:</strong> Like a normal distribution</li>
                    <li><strong>Low kurtosis:</strong> Flat peak, light tails (fewer extreme values)</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div class="topic-card">
                <h4>⚡ Why Kurtosis Matters in Business</h4>
                <p><strong>🚨 High kurtosis means:</strong></p>
                <ul>
                    <li>More extreme events than expected</li>
                    <li>Higher risk of outliers</li>
                    <li>Need for robust planning</li>
                </ul>
                <p><strong>📈 Business examples:</strong></p>
                <ul>
                    <li><strong>Stock returns:</strong> High kurtosis = more market crashes and booms</li>
                    <li><strong>Customer spending:</strong> Most spend little, few spend a lot</li>
                    <li><strong>Website traffic:</strong> Usually steady, but occasional viral spikes</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
        st.markdown("##### 🎯 Putting It All Together: Distribution Detective Work")
    
        with st.container():
            st.markdown("""
            **🔍 Your Distribution Analysis Checklist**
        
            1. **Start with a histogram:** What's the overall shape?
            2. **Check skewness:** Is it symmetric? Which direction does it lean?
            3. **Look at kurtosis:** Are there more extreme values than expected?
            4. **Use box plots:** Where are the quartiles? Any outliers?
            5. **Compare mean vs median:** Do they tell the same story?
        
            **💼 Business Decision Framework:**
            - **If symmetric →** Use mean, normal statistical methods work well
            - **If skewed →** Use median, be careful with predictions  
            - **If high kurtosis →** Plan for extreme events, use robust methods
            - **If bimodal →** You might have two distinct customer segments!
            """)
    
        st.markdown("##### 🚀 Distribution Analysis in Action")
    
        st.info("""
        **🎯 Real Business Scenario:**
    
        You're analyzing customer purchase amounts and see a right-skewed distribution:
        - **Mean:** $85 (pulled up by high spenders)
        - **Median:** $35 (typical customer)
        - **Mode:** $25 (most common purchase)
    
        **Business Insights:**
        1. **For marketing:** Target the typical $35 customer, not the $85 average
        2. **For inventory:** Stock products around the $25-$35 range most heavily
        3. **For VIP programs:** The high spenders (right tail) are your premium segment
        4. **For pricing:** Most customers are price-sensitive (cluster around $25)
    
        **Without distribution analysis, you'd miss these nuanced insights!**
        """)

    # Interactive Learning Section
    st.markdown("---")
    st.markdown("#### 🎮 Interactive Learning: Explore Real Data")

    # Initialize data generator
    datagen = DataGenerator()
    analyzer = StatisticalAnalyzer()
    plotter = StatisticalPlotter()

    # Dataset Selection
    dataset_choice = st.selectbox(
        "Choose a business dataset to analyze:",
        ["Customer Satisfaction Scores", "Monthly Sales Data", "Quality Control Metrics", "Stock Returns"],
        key="descriptive_dataset_select"
    )

    # Generate or load appropriate data
    if dataset_choice == "Customer Satisfaction Scores":
        customer_data = datagen.generate_customer_data(1000)
        analysis_data = customer_data['Satisfaction'].values
        data_context = "Customer satisfaction scores (1-10 scale) from 1000 customers"
        unit = "satisfaction points"
    
    elif dataset_choice == "Monthly Sales Data":
        sales_data = datagen.generate_sales_data(24)
        analysis_data = sales_data['Sales'].values
        data_context = "Monthly sales data over 2 years with seasonality"
        unit = "dollars"
    
    elif dataset_choice == "Quality Control Metrics":
        quality_data = datagen.generate_quality_control_data(50)
        analysis_data = quality_data['DefectRate'].values * 100  # Convert to percentage
        data_context = "Defect rates (%) from 50 production batches"
        unit = "percent"
    
    else:  # Stock Returns
        financial_data = datagen.generate_financial_data(252)
        analysis_data = financial_data['Returns'].values
        data_context = "Daily stock returns (%) over one trading year"
        unit = "percent"

    # Display data context
    st.info(f"📊 **Dataset:** {data_context}")

    # Section 1: Data Overview and Quality
    st.markdown("##### 1️⃣ Data Overview & Quality Check")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Data Points", f"{len(analysis_data):,}")
    with col2:
        missing_count = np.sum(np.isnan(analysis_data))
        st.metric("Missing Values", missing_count)
    with col3:
        outlier_indices, _ = analyzer.detect_outliers(analysis_data)
        st.metric("Outliers (IQR)", len(outlier_indices))
    with col4:
        data_range = np.max(analysis_data) - np.min(analysis_data)
        st.metric("Data Range", f"{data_range:.2f}")

    # Show raw data sample
    with st.expander("🔍 View Data Sample (First 20 values)"):
        sample_df = pd.DataFrame({
            'Index': range(1, min(21, len(analysis_data) + 1)),
            'Value': analysis_data[:20],
            'Formatted': [f"{val:.2f} {unit}" for val in analysis_data[:20]]
        })
        st.dataframe(sample_df, use_container_width=True, hide_index=True)

    # Section 2: Central Tendency Analysis
    st.markdown("##### 2️⃣ Central Tendency: Finding the 'Typical' Value")

    # Calculate descriptive statistics
    stats_summary = analyzer.descriptive_summary(analysis_data)

    # Interactive controls for central tendency
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
        <div class="topic-card">
            <h4>📊 The Three Measures</h4>
            <p><strong>Mean:</strong> Mathematical average of all values</p>
            <p><strong>Median:</strong> Middle value when data is sorted</p>
            <p><strong>Mode:</strong> Most frequently occurring value</p>
        </div>
        """, unsafe_allow_html=True)
    
        # Show when to use each measure
        show_guidance = st.checkbox("💡 Show guidance on when to use each measure", key="descriptive_guidance_checkbox")
        if show_guidance:
            st.markdown("""
            **🎯 When to Use Each Measure:**
            - **Mean:** Best for symmetric data without outliers
            - **Median:** Better when data has outliers or is skewed
            - **Mode:** Useful for categorical data or finding most common value
            """)

    with col2:
        # Central tendency metrics
        col2a, col2b, col2c = st.columns(3)
    
        with col2a:
            mean_color = "normal"
            st.metric("Mean", f"{stats_summary['mean']:.2f}", delta=None)
        
        with col2b:
            st.metric("Median", f"{stats_summary['median']:.2f}")
        
        with col2c:
            if not np.isnan(stats_summary['mode']):
                st.metric("Mode", f"{stats_summary['mode']:.2f}")
            else:
                st.metric("Mode", "No clear mode")
    
        # Interpretation
        mean_median_diff = abs(stats_summary['mean'] - stats_summary['median'])
        if mean_median_diff < 0.1 * stats_summary['std_dev']:
            st.success("✅ Mean ≈ Median: Data appears fairly symmetric")
        else:
            skew_direction = "right" if stats_summary['mean'] > stats_summary['median'] else "left"
            st.warning(f"⚠️ Mean ≠ Median: Data is skewed {skew_direction}")

    # Section 3: Variability Analysis
    st.markdown("##### 3️⃣ Variability: How Spread Out Is Your Data?")

    variability_cols = st.columns([1, 1])

    with variability_cols[0]:
        st.markdown("""
        <div class="topic-card">
            <h4>📏 Measures of Spread</h4>
            <p><strong>Standard Deviation:</strong> Average distance from mean</p>
            <p><strong>Variance:</strong> Standard deviation squared</p>
            <p><strong>IQR:</strong> Range containing middle 50% of data</p>
            <p><strong>Coefficient of Variation:</strong> Relative variability (std dev / mean)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with variability_cols[1]:
        # Variability metrics
        col3a, col3b = st.columns(2)
    
        with col3a:
            st.metric("Std Deviation", f"{stats_summary['std_dev']:.2f}")
            st.metric("Range", f"{stats_summary['range']:.2f}")
        
        with col3b:
            st.metric("IQR", f"{stats_summary['iqr']:.2f}")
            cv_display = f"{stats_summary['cv']:.3f}" if not np.isinf(stats_summary['cv']) else "∞"
            st.metric("CV", cv_display)
    
        # Variability interpretation
        if stats_summary['cv'] < 0.1:
            st.success("✅ Low variability: Data is quite consistent")
        elif stats_summary['cv'] < 0.3:
            st.info("ℹ️ Moderate variability: Some spread but reasonable")
        else:
            st.warning("⚠️ High variability: Data is quite spread out")

    # Section 4: Distribution Visualization and Analysis
    st.markdown("##### 4️⃣ Distribution Shape: Visual Data Exploration")

    # Create enhanced histogram
    fig_hist = plotter.create_histogram(
        analysis_data, 
        title=f"{dataset_choice} - Distribution Analysis",
        bins=st.slider("Number of histogram bins:", 10, 50, 25),
        show_stats=True
    )
    st.plotly_chart(fig_hist, use_container_width=True)

    # Distribution shape analysis
    col4a, col4b = st.columns(2)

    with col4a:
        st.markdown("""
        <div class="topic-card">
            <h4>📐 Shape Analysis</h4>
        </div>
        """, unsafe_allow_html=True)
    
        # Shape metrics
        col4a1, col4a2 = st.columns(2)
        with col4a1:
            st.metric("Skewness", f"{stats_summary['skewness']:.3f}")
        with col4a2:
            st.metric("Kurtosis", f"{stats_summary['kurtosis']:.3f}")
    
        # Interpretation
        if abs(stats_summary['skewness']) < 0.5:
            st.success("✅ Approximately symmetric")
        elif stats_summary['skewness'] > 0.5:
            st.warning("➡️ Right-skewed (long tail on right)")
        else:
            st.warning("⬅️ Left-skewed (long tail on left)")
    
        if abs(stats_summary['kurtosis']) < 0.5:
            st.info("📊 Normal tail thickness")
        elif stats_summary['kurtosis'] > 0.5:
            st.warning("📈 Heavy tails (more extreme values)")
        else:
            st.info("📉 Light tails (fewer extreme values)")

    with col4b:
        # Box plot
        fig_box = plotter.create_box_plot(
            [analysis_data], 
            [dataset_choice],
            title="Distribution Summary (Box Plot)"
        )
        st.plotly_chart(fig_box, use_container_width=True)

    # Section 5: Outlier Detection
    st.markdown("##### 5️⃣ Outlier Detection: Identifying Unusual Values")

    outlier_method = st.radio(
        "Choose outlier detection method:",
        ["IQR Method", "Z-Score Method", "Modified Z-Score"],
        horizontal=True
    )

    method_map = {
        "IQR Method": "iqr",
        "Z-Score Method": "zscore",
        "Modified Z-Score": "modified_zscore"
    }

    outlier_indices, outlier_values = analyzer.detect_outliers(
        analysis_data, 
        method=method_map[outlier_method]
    )

    col5a, col5b = st.columns([1, 1])

    with col5a:
        st.metric("Outliers Found", len(outlier_indices))
        st.metric("Outlier Percentage", f"{100 * len(outlier_indices) / len(analysis_data):.1f}%")
    
        if len(outlier_values) > 0:
            st.write("**Outlier Values:**")
            outlier_df = pd.DataFrame({
                'Index': outlier_indices,
                'Value': outlier_values,
                'Z-Score': np.abs((outlier_values - stats_summary['mean']) / stats_summary['std_dev'])
            })
            st.dataframe(outlier_df.head(10), use_container_width=True)
        
    with col5b:
        st.markdown("""
        **🔍 Outlier Detection Methods:**
    
        **IQR Method:** Values beyond Q1 - 1.5×IQR or Q3 + 1.5×IQR
    
        **Z-Score:** Values more than 3 standard deviations from mean
    
        **Modified Z-Score:** Uses median instead of mean (robust to outliers)
        """)

    # Section 6: Business Insights
    st.markdown("##### 6️⃣ Business Insights & Interpretation")

    insight_container = st.container()
    with insight_container:
        if dataset_choice == "Customer Satisfaction Scores":
            st.markdown("""
            <div class="bridge-card">
                <h3>💼 Business Interpretation</h3>
                <p><strong>Customer Satisfaction Analysis:</strong></p>
                <ul>
                    <li>Average satisfaction: {:.1f}/10 - {}</li>
                    <li>Consistency: {} (CV = {:.3f})</li>
                    <li>Distribution: {}</li>
                </ul>
                <p><strong>Action Items:</strong> {}</p>
            </div>
            """.format(
                stats_summary['mean'],
                "Excellent" if stats_summary['mean'] > 8 else "Good" if stats_summary['mean'] > 6 else "Needs Improvement",
                "Very consistent" if stats_summary['cv'] < 0.2 else "Moderately consistent" if stats_summary['cv'] < 0.4 else "Highly variable",
                stats_summary['cv'],
                "Symmetric - balanced feedback" if abs(stats_summary['skewness']) < 0.5 else "Skewed - investigate extreme responses",
                "Focus on consistency" if stats_summary['cv'] > 0.3 else "Investigate low scores" if stats_summary['mean'] < 7 else "Maintain current service quality"
            ), unsafe_allow_html=True)
    
        elif dataset_choice == "Monthly Sales Data":
            growth_rate = (analysis_data[-1] - analysis_data[0]) / analysis_data[0] * 100
            st.markdown("""
            <div class="bridge-card">
                <h3>💼 Business Interpretation</h3>
                <p><strong>Sales Performance Analysis:</strong></p>
                <ul>
                    <li>Average monthly sales: ${:,.0f}</li>
                    <li>Overall growth: {:.1f}% over the period</li>
                    <li>Sales volatility: {} (CV = {:.3f})</li>
                    <li>Seasonality: {}</li>
                </ul>
                <p><strong>Strategic Focus:</strong> {}</p>
            </div>
            """.format(
                stats_summary['mean'],
                growth_rate,
                "Low" if stats_summary['cv'] < 0.15 else "Moderate" if stats_summary['cv'] < 0.3 else "High",
                stats_summary['cv'],
                "Clear seasonal pattern visible" if stats_summary['cv'] > 0.2 else "Relatively stable throughout year",
                "Reduce volatility" if stats_summary['cv'] > 0.3 else "Maintain growth trajectory" if growth_rate > 10 else "Investigate growth opportunities"
            ), unsafe_allow_html=True)
    
        elif dataset_choice == "Quality Control Metrics":
            avg_defect_rate = stats_summary['mean']
            st.markdown("""
            <div class="bridge-card">
                <h3>💼 Business Interpretation</h3>
                <p><strong>Quality Control Analysis:</strong></p>
                <ul>
                    <li>Average defect rate: {:.2f}%</li>
                    <li>Quality consistency: {} (CV = {:.3f})</li>
                    <li>Process control: {}</li>
                    <li>Outlier batches: {} ({:.1f}%)</li>
                </ul>
                <p><strong>Quality Action:</strong> {}</p>
            </div>
            """.format(
                avg_defect_rate,
                "Excellent" if stats_summary['cv'] < 0.5 else "Good" if stats_summary['cv'] < 1.0 else "Poor",
                stats_summary['cv'],
                "Under control" if avg_defect_rate < 3 and stats_summary['cv'] < 1 else "Needs attention",
                len(outlier_indices),
                100 * len(outlier_indices) / len(analysis_data),
                "Monitor for process drift" if avg_defect_rate < 2 else "Investigate root causes" if len(outlier_indices) > 3 else "Implement process improvements"
            ), unsafe_allow_html=True)
    
        else:  # Stock Returns
            annual_volatility = stats_summary['std_dev'] * np.sqrt(252)  # Annualized
            st.markdown("""
            <div class="bridge-card">
                <h3>💼 Business Interpretation</h3>
                <p><strong>Investment Risk Analysis:</strong></p>
                <ul>
                    <li>Average daily return: {:.3f}%</li>
                    <li>Annualized volatility: {:.1f}%</li>
                    <li>Risk level: {}</li>
                    <li>Return distribution: {}</li>
                </ul>
                <p><strong>Investment Insight:</strong> {}</p>
            </div>
            """.format(
                stats_summary['mean'],
                annual_volatility,
                "Low" if annual_volatility < 15 else "Moderate" if annual_volatility < 25 else "High",
                "Symmetric" if abs(stats_summary['skewness']) < 0.5 else "Skewed - tail risk present",
                "Suitable for conservative investors" if annual_volatility < 15 else "Consider risk tolerance" if annual_volatility < 30 else "High-risk investment - diversification recommended"
            ), unsafe_allow_html=True)

    # Key Takeaways and Next Steps
    st.markdown("---")
    st.markdown("#### 🎯 Key Takeaways from Descriptive Statistics")

    st.success("""
    **🧠 What You've Learned:**

    1. **Data Understanding:** How to assess data types, quality, and context
    2. **Central Tendency:** Finding typical values using mean, median, and mode
    3. **Variability:** Measuring data spread with standard deviation, variance, and IQR
    4. **Distribution Analysis:** Understanding data shape, skewness, and outliers
    5. **Business Application:** Translating statistical insights into actionable business decisions

    **🔑 Core Insight:** Descriptive statistics transform overwhelming datasets into meaningful business intelligence.
    """)

    # Bridge to next module
    st.markdown("""
    <div class="bridge-card">
        <h3>➡️ Bridge to Probability: From "What Happened?" to "What Might Happen?"</h3>
        <p><strong>You've mastered describing historical data.</strong> Descriptive statistics tells you what happened in the past - customer satisfaction was 7.2/10, sales averaged $50K per month.</p>
        <p><strong>Next challenge:</strong> But what about the future? What's the probability next month's sales will exceed $60K? What's the chance of a defect in the next batch?</p>
        <p><strong>Probability theory</strong> takes your descriptive insights and helps you quantify uncertainty about future outcomes. It's the bridge from historical analysis to predictive decision-making.</p>
    </div>
    """, unsafe_allow_html=True)

        # Navigation handled by main app
    
        # Footer
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; padding: 1rem; background: rgba(255,255,255,0.05); border-radius: 15px;">
            <h4 style="color: #4a90e2; font-size: 1.1rem;">📊 Descriptive Statistics: Foundation Complete</h4>
            <p style="font-size: 0.9rem; color: #87ceeb;">You've transformed from working with abstract mathematical functions to extracting insights from real business data. Ready for the next wave?</p>
            <div style="margin-top: 10px; font-size: 1.2rem;">🌊 📈 🧭</div>
        </div>
        """, unsafe_allow_html=True)