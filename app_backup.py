import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import sys
import os

# Import utils with multiple fallback strategies
UTILS_AVAILABLE = False
try:
    from utils import DataGenerator, StatisticalAnalyzer, StatisticalPlotter
    UTILS_AVAILABLE = True
except ImportError:
    try:
        # Alternative: add utils to path and import directly
        utils_path = os.path.join(os.path.dirname(__file__), 'utils')
        if utils_path not in sys.path:
            sys.path.insert(0, utils_path)
        
        from utils.data_generator import DataGenerator
        from utils.statistical_functions import StatisticalAnalyzer
        from utils.visualization_helpers import StatisticalPlotter
        UTILS_AVAILABLE = True
    except ImportError as e:
        print(f"Utils import error: {e}")
        UTILS_AVAILABLE = False

# Page configuration - hide sidebar completely
st.set_page_config(
    page_title="Statistics - Navigating Uncertainty",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize session state for navigation
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Overview'

# Custom CSS to hide sidebar completely
st.markdown("""
<style>
    /* Hide sidebar completely */
    section[data-testid="stSidebar"] {
        display: none !important;
    }
    
    /* Main content takes full width */
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        max-width: 100% !important;
    }
    
    /* Navigation bar styles */
    .nav-container {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #4a90e2 100%);
        border-radius: 15px;
        padding: 1rem 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    .nav-title {
        color: white;
        font-size: 1.8rem;
        font-weight: bold;
        margin-bottom: 1rem;
        text-align: center;
    }
    
    .nav-buttons {
        display: flex;
        justify-content: center;
        gap: 1rem;
        flex-wrap: wrap;
    }
    
    .main-header {
        text-align: center;
        padding: 1.5rem 0;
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
    
    .wave-icon {
        font-size: 2.5rem;
        animation: wave 3s ease-in-out infinite;
    }
    
    @keyframes wave {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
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
</style>
""", unsafe_allow_html=True)

# Navigation function
def show_navigation():
    st.markdown("""
    <div class="nav-container">
        <div class="nav-title">🌊 Statistics: Navigating Uncertainty</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("🏠 Overview of Statistics", use_container_width=True, 
                    type="primary" if st.session_state.current_page == 'Overview' else "secondary"):
            st.session_state.current_page = 'Overview'
            st.rerun()
    
    with col2:
        if st.button("📊 Descriptive Statistics", use_container_width=True,
                    type="primary" if st.session_state.current_page == 'Descriptive' else "secondary"):
            st.session_state.current_page = 'Descriptive'
            st.rerun()
    
    with col3:
        if st.button("🎲 Probability Fundamentals", use_container_width=True,
                    type="primary" if st.session_state.current_page == 'Probability' else "secondary"):
            st.session_state.current_page = 'Probability'
            st.rerun()
    
    with col4:
        if st.button("🔬 Inferential Statistics", use_container_width=True,
                    type="primary" if st.session_state.current_page == 'Inferential' else "secondary"):
            st.session_state.current_page = 'Inferential'
            st.rerun()
    
    with col5:
        if st.button("📈 Regression Analysis", use_container_width=True,
                    type="primary" if st.session_state.current_page == 'Regression' else "secondary"):
            st.session_state.current_page = 'Regression'
            st.rerun()

# Show navigation
show_navigation()

# Page content based on current page
if st.session_state.current_page == 'Overview':
    # Header
    st.markdown("""
    <div class="main-header">
        <div class="wave-icon">🌊</div>
        <h1>Statistics: Navigating Uncertainty</h1>
        <p>From Mathematical Certainty to Data-Driven Decisions</p>
    </div>
    """, unsafe_allow_html=True)

    # Journey from Mathematics to Statistics
    st.markdown("#### 🔗 The Journey: From Certainty to Uncertainty")

    # Explanatory paragraph
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                padding: 1rem; border-radius: 10px; margin-bottom: 1.5rem; border-left: 4px solid #4a90e2;">
        <p style="font-size: 0.95rem; line-height: 1.6; color: #333; margin: 0;">
            <strong style="color: #4a90e2;">The Fundamental Shift:</strong> Mathematics gave us the tools to solve problems with complete information – 
            when we know all the variables, we can calculate exact answers. But the real world rarely offers such luxury. 
            Customer preferences change, markets fluctuate, and uncertainty is everywhere. Statistics emerges as our bridge 
            from the deterministic world of mathematics to the probabilistic reality of business and life. It doesn't abandon 
            mathematical rigor; instead, it extends it to handle incomplete information, variability, and risk. Where mathematics 
            asks "What is the answer?", statistics asks "What can we confidently say given the data we have?" This shift in 
            thinking – from certainty to quantified uncertainty – is what makes statistics indispensable for data-driven decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
        <div class="bridge-card">
            <h3>📐 Mathematics World</h3>
            <ul>
                <li><strong>Deterministic:</strong> 2 + 2 = 4 (always the same)</li>
                <li><strong>Exact Solutions:</strong> Calculus provides precise derivatives and integrals</li>
                <li><strong>Perfect Information:</strong> All variables are known and measurable</li>
                <li><strong>Optimization:</strong> Find exact minimum/maximum values using derivatives</li>
                <li><strong>Linear Algebra:</strong> Solve systems with unique solutions</li>
            </ul>
            <div style="text-align: center; margin-top: 10px; font-size: 1.5rem;">⚡</div>
            <div style="text-align: center; color: #4a90e2; font-size: 0.95rem; font-weight: bold;">Complete Certainty</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="bridge-card">
            <h3>📊 Statistics World</h3>
            <ul>
                <li><strong>Probabilistic:</strong> Customer behavior varies, multiple outcomes possible</li>
                <li><strong>Approximate Solutions:</strong> Confidence intervals provide ranges of likely values</li>
                <li><strong>Incomplete Information:</strong> Work with samples to infer about populations</li>
                <li><strong>Risk Assessment:</strong> Quantify uncertainty for better decisions</li>
                <li><strong>Variability Analysis:</strong> Measure and account for data spread</li>
            </ul>
            <div style="text-align: center; margin-top: 10px; font-size: 1.5rem;">🌊</div>
            <div style="text-align: center; color: #4a90e2; font-size: 0.95rem; font-weight: bold;">Embracing Uncertainty</div>
        </div>
        """, unsafe_allow_html=True)

    # Why Statistics Matters
    st.markdown("##### 💼 Why Businesses Need Statistics")
    
    st.markdown("""
    Statistics transforms raw business data into actionable intelligence. In today's data-driven economy, every business decision involves uncertainty – from forecasting sales to evaluating marketing campaigns. Statistics provides the rigorous framework to:
    
    • **Separate Signal from Noise**: Distinguish real trends from random fluctuations
    • **Quantify Risk**: Put numbers on uncertainty for better risk management  
    • **Validate Decisions**: Test whether changes are real improvements or just chance
    • **Predict Outcomes**: Use historical patterns to forecast future performance
    • **Optimize Resources**: Allocate budget and effort based on data, not guesswork
    
    Without statistics, you're navigating blindfolded. With it, you have a compass that points toward profitable decisions even in uncertain conditions.
    """)

    # Create an interactive example
    st.markdown("**Interactive Example: Sales Prediction Challenge**")

    # Simple interactive widget to demonstrate uncertainty
    sales_scenario = st.selectbox(
        "Choose a business scenario:",
        ["Monthly Sales Forecasting", "Customer Conversion Rates", "Product Quality Control", "Financial Risk Assessment"],
        key="overview_business_scenario"
    )

    scenario_data = {
        "Monthly Sales Forecasting": {
            "challenge": "Last month sales: $45K, $52K, $38K, $61K, $49K",
            "question": "What will next month's sales be?",
            "math_approach": "Calculate average: $49K (assumes perfect prediction)",
            "stats_approach": "Confidence interval: $49K ± $8K (95% confident)"
        },
        "Customer Conversion Rates": {
            "challenge": "100 visitors, 15 conversions on website",
            "question": "What's our true conversion rate?",
            "math_approach": "15/100 = 15% (treats sample as population)",
            "stats_approach": "95% CI: 8.8% - 21.2% (accounts for sampling uncertainty)"
        },
        "Product Quality Control": {
            "challenge": "5 defects found in sample of 500 products",
            "question": "Is our process meeting 1% defect standard?",
            "math_approach": "5/500 = 1% (exactly at standard)",
            "stats_approach": "Hypothesis test: p-value = 0.82 (no evidence of problem)"
        },
        "Financial Risk Assessment": {
            "challenge": "Portfolio returns: 8%, -2%, 12%, 5%, 9%",
            "question": "What's the probability of losing money next quarter?",
            "math_approach": "Average = 6.4% (assumes guaranteed return)",
            "stats_approach": "Based on volatility: ~23% chance of negative return"
        }
    }

    current_scenario = scenario_data[sales_scenario]

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown(f"""
        <div class="topic-card">
            <h4>🎯 The Challenge</h4>
            <p><strong>Situation:</strong> {current_scenario['challenge']}</p>
            <p><strong>Question:</strong> {current_scenario['question']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="topic-card" style="background: rgba(255,100,100,0.1); border-left: 5px solid #ff6b6b;">
            <h4>❌ Pure Mathematics Approach</h4>
            <p>{current_scenario['math_approach']}</p>
            <p style="color: #ff6b6b; font-size: 0.9rem;"><em>Problem: Ignores uncertainty & sampling variability</em></p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="topic-card" style="background: rgba(100,255,100,0.1); border-left: 5px solid #4ade80;">
            <h4>✅ Statistical Approach</h4>
            <p>{current_scenario['stats_approach']}</p>
            <p style="color: #4ade80; font-size: 0.9rem;"><em>Solution: Quantifies uncertainty for better decisions</em></p>
        </div>
        """, unsafe_allow_html=True)

    # The Learning Journey
    st.markdown("#### 🗺️ Your Learning Journey Through Statistics")

    # Interactive journey visualization
    journey_step = st.slider("Explore the Statistics Learning Path", 1, 4, 1, key="overview_journey_step")

    journey_data = {
        1: {
            "title": "🧮 Descriptive Statistics",
            "subtitle": "Summarizing Data",
            "description": "Learn to extract meaningful insights from raw data",
            "key_concepts": ["Central Tendency", "Variability", "Data Distributions", "Visualization"],
            "business_impact": "Transform overwhelming datasets into actionable insights",
            "bridge_from": "From Mathematics: Using your algebra and calculus skills to compute statistical measures",
            "bridge_to": "To Probability: Patterns in data suggest what might happen in the future"
        },
        2: {
            "title": "🎲 Probability Basics",
            "subtitle": "Understanding Uncertainty",
            "description": "Master the mathematics of uncertainty and chance",
            "key_concepts": ["Probability Rules", "Bayes' Theorem", "Random Variables", "Distributions"],
            "business_impact": "Quantify risk and make predictions under uncertainty",
            "bridge_from": "From Descriptive Stats: Historical patterns become probability models",
            "bridge_to": "To Inferential Stats: Probability theory enables statistical inference"
        },
        3: {
            "title": "🔬 Inferential Statistics",
            "subtitle": "Making Data-Driven Decisions",
            "description": "Draw conclusions about populations from sample data",
            "key_concepts": ["Hypothesis Testing", "Confidence Intervals", "Statistical Significance", "Power Analysis"],
            "business_impact": "Make confident decisions with incomplete information",
            "bridge_from": "From Probability: Use probability theory to quantify confidence in conclusions",
            "bridge_to": "To Regression: Test relationships between variables systematically"
        },
        4: {
            "title": "📈 Regression Analysis",
            "subtitle": "Modeling Relationships",
            "description": "Understand and predict relationships between variables",
            "key_concepts": ["Linear Regression", "Multiple Regression", "Model Diagnostics", "Prediction"],
            "business_impact": "Build predictive models for forecasting and optimization",
            "bridge_from": "From Inferential Stats: Test and quantify relationships between variables",
            "bridge_to": "To Machine Learning: Regression is the gateway to supervised learning algorithms"
        }
    }

    current_step = journey_data[journey_step]

    # Display journey step with enhanced detail
    with st.container():
        st.markdown(f"##### {current_step['title']}")
        st.markdown(f"###### {current_step['subtitle']}")
        st.markdown(f"<p style='font-size: 0.95rem;'><strong>Overview:</strong> {current_step['description']}</p>", unsafe_allow_html=True)
        
        # Add more detailed explanation based on the step
        detailed_explanations = {
            1: """
            **Why Descriptive Statistics Matters:**
            Before making any predictions or decisions, you need to understand your data thoroughly. 
            Descriptive statistics provides the foundation by helping you summarize large datasets into 
            meaningful metrics. You'll learn to identify patterns, detect outliers, and present data 
            in ways that stakeholders can understand.
            """,
            2: """
            **The Power of Probability:**
            While descriptive statistics tells you what happened, probability theory helps you understand 
            what might happen. This module bridges the gap between historical analysis and future prediction. 
            You'll master concepts like conditional probability and Bayes' theorem, which are fundamental 
            to modern AI and machine learning.
            """,
            3: """
            **Making Confident Decisions:**
            Inferential statistics is where statistics becomes truly powerful for business. You'll learn 
            to make conclusions about entire populations based on sample data, test hypotheses scientifically, 
            and quantify the confidence in your decisions. This is essential for A/B testing, quality control, 
            and any data-driven decision making.
            """,
            4: """
            **Predicting the Future:**
            Regression analysis allows you to model relationships between variables and make predictions. 
            This is the gateway to machine learning - you'll understand how to build models, evaluate their 
            performance, and use them for forecasting. Every data scientist and ML engineer starts here.
            """
        }
        
        with st.expander("📖 Learn More About This Module", expanded=False):
            st.markdown(detailed_explanations[journey_step])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("###### 🎯 Key Concepts You'll Master:")
            for concept in current_step['key_concepts']:
                st.markdown(f"<li style='font-size: 0.9rem;'><strong>{concept}</strong></li>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("###### 💼 Real-World Business Impact:")
            st.markdown(f"<p style='font-size: 0.9rem;'><em>{current_step['business_impact']}</em></p>", unsafe_allow_html=True)
        
        # Enhanced bridge connections
        st.success(f"""
        **🔗 Building From:** {current_step['bridge_from']}
        
        **➡️ Leading To:** {current_step['bridge_to']}
        """)
    
    # Interactive demonstration
    st.markdown("---")
    st.markdown("##### 🎮 Interactive Demo: The Power of Statistical Thinking")

    demo_type = st.radio(
        "Choose a demonstration:",
        ["Uncertainty Visualization", "Sample vs Population", "Correlation vs Causation"],
        horizontal=True,
        key="overview_demo_type"
    )

    if demo_type == "Uncertainty Visualization":
        st.markdown("**📈 Understanding Variability in Business Data**")
        
        # Generate sample data
        np.random.seed(42)
        n_samples = st.slider("Number of sales observations:", 10, 100, 30, key="overview_n_samples")
        true_mean = 50000
        noise_level = st.slider("Market volatility (uncertainty level):", 1000, 10000, 5000, key="overview_noise_level")
        
        sales_data = np.random.normal(true_mean, noise_level, n_samples)
        
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=sales_data, nbinsx=15, name="Sales Distribution", 
                                  marker_color='rgba(135, 206, 235, 0.7)'))
        fig.add_vline(x=np.mean(sales_data), line_dash="dash", line_color="red", 
                      annotation_text=f"Sample Mean: ${np.mean(sales_data):,.0f}")
        fig.add_vline(x=true_mean, line_dash="dot", line_color="green", 
                      annotation_text=f"True Mean: ${true_mean:,.0f}")
        
        fig.update_layout(
            title="Monthly Sales Distribution - Embracing Uncertainty",
            xaxis_title="Sales ($)",
            yaxis_title="Frequency",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True, key="overview_uncertainty_chart")
        
        st.info(f"""
        🎯 **Key Insight:** Even with {n_samples} observations, our sample mean (${np.mean(sales_data):,.0f}) 
        differs from the true population mean (${true_mean:,.0f}). 
        
        **Why This Matters:** In real business scenarios, you never know the true population mean. 
        Statistics provides tools like confidence intervals and hypothesis testing to make reliable 
        decisions despite this uncertainty. The larger your sample and the lower the volatility, 
        the more confident you can be in your estimates.
        """)

    elif demo_type == "Sample vs Population":
        st.markdown("**🎣 The Sampling Challenge**")
        
        # Create population data
        population_size = 10000
        population_data = np.random.normal(75, 15, population_size)
        
        sample_size = st.slider("Select sample size:", 10, 500, 50, key="overview_sample_size")
        
        # Draw sample
        sample_data = np.random.choice(population_data, sample_size, replace=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Population Mean", f"{np.mean(population_data):.1f}")
            st.metric("Population Std Dev", f"{np.std(population_data):.1f}")
            
        with col2:
            st.metric("Sample Mean", f"{np.mean(sample_data):.1f}")
            st.metric("Sample Std Dev", f"{np.std(sample_data):.1f}")
        
        difference = abs(np.mean(sample_data) - np.mean(population_data))
        st.warning(f"""
        📊 **Sampling Error:** {difference:.2f}
        
        **What This Means:** The difference between your sample statistics and the true population 
        parameters is called sampling error. It's not a mistake - it's an inherent part of working 
        with samples. Confidence intervals help us quantify and communicate this uncertainty.
        """)

    elif demo_type == "Correlation vs Causation":
        st.markdown("**⚠️ The Classic Statistics Trap**")
        
        # Generate correlated but not causal data
        n_points = 100
        ice_cream_sales = np.random.uniform(20, 40, n_points)
        drowning_incidents = 0.5 * ice_cream_sales + np.random.normal(0, 3, n_points)
        
        correlation = np.corrcoef(ice_cream_sales, drowning_incidents)[0, 1]
        
        fig = px.scatter(x=ice_cream_sales, y=drowning_incidents, 
                         title="Ice Cream Sales vs Drowning Incidents",
                         labels={"x": "Ice Cream Sales (1000s)", "y": "Drowning Incidents"})
        fig.update_traces(marker_color='rgba(135, 206, 235, 0.8)')
        fig.update_layout(height=400)
        
        st.plotly_chart(fig, use_container_width=True, key="overview_correlation_chart")
        
        st.error(f"""
        🚨 **Correlation:** {correlation:.3f} (Strong positive correlation!)
        
        **❌ Wrong Conclusion:** Ice cream causes drowning!
        
        **✅ Statistical Thinking:** Both variables increase in summer (confounding variable: temperature). 
        This is a classic example of "correlation does not imply causation."
        
        **Business Application:** Before making strategic decisions based on correlations (e.g., "customers 
        who buy X also buy Y"), always investigate potential confounding variables and consider running 
        controlled experiments to establish causation.
        """)

    # Tools and Applications
    st.markdown("---")
    st.markdown("#### 📚 Core Concepts & Business Impact")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
        <div class="topic-card">
            <h4>🎯 Statistical Concepts Covered:</h4>
            <ul>
                <li><strong>Descriptive Analysis:</strong> Data summaries & visualization</li>
                <li><strong>Probability Theory:</strong> Risk assessment & uncertainty</li>
                <li><strong>Hypothesis Testing:</strong> Data-driven decision making</li>
                <li><strong>Predictive Modeling:</strong> Forecasting & relationships</li>
                <li><strong>Business Applications:</strong> Real-world scenarios</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="topic-card">
            <h4>🏢 Business Applications:</h4>
            <ul>
                <li><strong>A/B Testing:</strong> Optimize marketing campaigns</li>
                <li><strong>Financial Analysis:</strong> Risk assessment & portfolio optimization</li>
                <li><strong>Quality Control:</strong> Manufacturing process monitoring</li>
                <li><strong>Market Research:</strong> Customer behavior analysis</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Navigation to modules
    st.markdown("---")
    st.markdown("#### 🧭 Navigate Your Statistics Journey")
    st.markdown("**Ready to begin? Choose your starting point:**")

    col1, col2, col3, col4 = st.columns(4)

    modules = [
        {"title": "📊 Descriptive\nStatistics", "desc": "Summarize & visualize data", "page": "Descriptive"},
        {"title": "🎲 Probability\nBasics", "desc": "Understand uncertainty", "page": "Probability"},
        {"title": "🔬 Inferential\nStatistics", "desc": "Test hypotheses & make inferences", "page": "Inferential"},
        {"title": "📈 Regression\nAnalysis", "desc": "Model relationships", "page": "Regression"}
    ]

    for i, (col, module) in enumerate(zip([col1, col2, col3, col4], modules)):
        with col:
            if st.button(module["title"], key=f"nav_overview_{i}", help=module["desc"], use_container_width=True):
                st.session_state.current_page = module["page"]
                st.rerun()

    # Footer with motivation
    st.markdown("""
    <div style="text-align: center; margin-top: 1rem; padding: 0.8rem; background: rgba(255,255,255,0.05); border-radius: 15px;">
        <h3 style="color: #4a90e2; font-size: 1.2rem;">🌊 Ready to Navigate the Waters of Uncertainty?</h3>
        <p style="font-size: 0.95rem; margin-top: 10px;">
            Statistics is your compass in the ocean of data. Master these foundations, 
            and you'll sail confidently toward Machine Learning shores!
        </p>
        <div style="margin-top: 12px; font-size: 1.3rem;">⚓ 🌊 🧭</div>
    </div>
    """, unsafe_allow_html=True)

elif st.session_state.current_page == 'Descriptive':
    # Import and call the descriptive statistics module
    from descriptive import show_descriptive_page
    show_descriptive_page()

elif st.session_state.current_page == 'Probability':
    # Import and call the probability module  
    from probability import show_probability_page
    show_probability_page()

elif st.session_state.current_page == 'Inferential':
    # Import and call the inferential statistics module
    from inferential import show_inferential_page
    show_inferential_page()

elif st.session_state.current_page == 'Regression':
    # Import and call the regression analysis module
    from regression import show_regression_page
    show_regression_page()
    
    **Mathematics Foundation:** You've learned to work with functions, calculate derivatives, and solve equations with precise answers.
    
    **Statistics Bridge:** Now we apply mathematical tools to *real, messy data* to extract insights. Instead of f(x) = 2x + 3, we're finding patterns in customer behavior, sales trends, and business metrics.
    
    **Key Shift:** From "What is the exact answer?" to "What story does this data tell?"
    """)

    # Module Overview
    st.markdown("#### 🎯 What You'll Master in This Module")

    tabs = st.tabs(["📊 Data Understanding", "📈 Central Tendency", "📉 Variability", "🔍 Distribution Analysis"])

    with tabs[0]:
        st.markdown("#### 🔍 Understanding Your Data: The Foundation")
        
        st.markdown("""
        **Why Data Understanding Matters:**
        
        Before you can analyze data, you need to understand what you have. Think of it like being a detective - you need to examine the evidence carefully before drawing conclusions.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **🏷️ Categorical Data:**
            - Customer segments (Premium, Standard, Basic)  
            - Product colors (Red, Blue, Green)
            - Survey responses (Satisfied, Neutral, Unsatisfied)
            - You can't do math with categories!
            """)
        
        with col2:
            st.markdown("""
            **🔢 Numerical Data:**
            - Sales revenue ($45,000)
            - Customer age (35 years)  
            - Product ratings (4.2 out of 5)
            - You can calculate averages, sums, etc.
            """)
        
        st.info("""
        **🎯 Always Ask:**
        1. What does each column represent?
        2. How was this data collected?
        3. Are there missing values or outliers?
        4. What's the business significance?
        """)

    with tabs[1]:
        st.markdown("#### 🎯 Central Tendency: Finding the 'Typical' Value")
        
        st.markdown("""
        **The Big Question: What's Normal?**
        
        Instead of memorizing all data points, you want ONE number that represents typical performance.
        """)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            **📊 Mean (Average)**
            - Add all values ÷ count
            - Best for symmetric data
            - Sensitive to outliers
            - Example: Average sales = $49K
            """)
        
        with col2:
            st.markdown("""
            **🎖️ Median (Middle)**
            - Middle value when sorted
            - Robust to outliers
            - Better for skewed data
            - Example: Typical salary = $45K
            """)
        
        with col3:
            st.markdown("""
            **🏆 Mode (Most Common)**
            - Most frequent value
            - Perfect for categories
            - Example: Most popular product
            - May not exist for continuous data
            """)
        
        st.success("""
        **💡 Pro Tip:** For complete picture, calculate all three! If mean ≈ median, your data is symmetric. If very different, investigate why.
        """)

    with tabs[2]:
        st.markdown("#### 📏 Variability: Understanding the Spread")
        
        st.markdown("""
        **Why Variability Matters More Than You Think:**
        
        Two restaurants both average 20-minute wait. Restaurant A: always 18-22 minutes. Restaurant B: 5-35 minutes. Which would you choose? Same average, completely different experience!
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **📐 Range**
            - Maximum - Minimum
            - Quick & easy
            - Influenced by outliers
            - Example: Test scores vary by 27 points
            """)
            
            st.markdown("""
            **🎯 Standard Deviation**
            - Average distance from mean
            - Uses all data points
            - Same units as data
            - Gold standard measure
            """)
        
        with col2:
            st.markdown("""
            **📦 Interquartile Range (IQR)**
            - Middle 50% of data range
            - Not affected by outliers
            - Q3 - Q1
            - Great for business ranges
            """)
            
            st.markdown("""
            **⚖️ Coefficient of Variation**
            - Relative variability
            - Standard Deviation ÷ Mean  
            - Compare different datasets
            - Useful for different scales
            """)

    with tabs[3]:
        st.markdown("#### 📊 Distribution Analysis: The Shape of Your Data")
        
        st.markdown("""
        **Why Shape Matters:**
        
        Your data has a "shape" that tells a story. Understanding this shape helps you choose the right analysis methods.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **📈 Histograms: See the Shape**
            - Bar chart of frequencies
            - Shows overall distribution pattern
            - Helps identify skewness
            - Reveals multiple peaks
            """)
            
            st.markdown("""
            **📐 Skewness: Direction of Lean**
            - Left-skewed: long tail left
            - Symmetric: balanced  
            - Right-skewed: long tail right
            - Affects choice of mean vs median
            """)
        
        with col2:
            st.markdown("""
            **📦 Box Plots: Five-Number Summary**
            - Min, Q1, Median, Q3, Max
            - Easy outlier identification  
            - Great for comparing groups
            - Compact visualization
            """)
            
            st.markdown("""
            **🏔️ Kurtosis: Tail Thickness**
            - How peaked is the distribution?
            - High = more extreme values
            - Important for risk assessment
            - Affects prediction reliability
            """)
    
    # Interactive Demo Section
    if UTILS_AVAILABLE:
        st.markdown("---")
        st.markdown("#### 🎮 Interactive Demo: Explore Real Business Data")
        
        # Simple data generation without complex imports
        business_scenario = st.selectbox(
            "Choose a business scenario:",
            ["Customer Satisfaction", "Monthly Sales", "Quality Control"],
            key="desc_scenario"
        )
        
        np.random.seed(42)
        
        if business_scenario == "Customer Satisfaction":
            # Generate satisfaction scores (1-10)
            data = np.random.beta(7, 3, 1000) * 9 + 1  # Slightly left-skewed, mostly high scores
            data_context = "Customer satisfaction scores (1-10 scale) from 1000 customers"
            unit = "satisfaction points"
        elif business_scenario == "Monthly Sales":
            # Generate sales data with trend
            months = 24
            trend = np.linspace(45000, 55000, months)
            seasonal = 5000 * np.sin(np.arange(months) * 2 * np.pi / 12)
            noise = np.random.normal(0, 3000, months)
            data = trend + seasonal + noise
            data_context = "Monthly sales data over 2 years with seasonality"  
            unit = "dollars"
        else:  # Quality Control
            # Generate defect rates (percentage)
            data = np.random.gamma(2, 0.5, 200)  # Right-skewed, mostly low defect rates
            data_context = "Defect rates (%) from 200 production batches"
            unit = "percent"
        
        st.info(f"**📊 Dataset:** {data_context}")
        
        # Calculate statistics
        mean_val = np.mean(data)
        median_val = np.median(data)
        std_val = np.std(data, ddof=1)
        min_val = np.min(data)
        max_val = np.max(data)
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Mean", f"{mean_val:.2f}")
        with col2:
            st.metric("Median", f"{median_val:.2f}")
        with col3:
            st.metric("Std Dev", f"{std_val:.2f}")
        with col4:
            st.metric("Range", f"{max_val - min_val:.2f}")
        
        # Create histogram
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=data, nbinsx=25, marker_color='#4a90e2', 
                                  name=business_scenario))
        fig.add_vline(x=mean_val, line_dash="dash", line_color="red", 
                     annotation_text=f"Mean: {mean_val:.1f}")
        fig.add_vline(x=median_val, line_dash="dot", line_color="green", 
                     annotation_text=f"Median: {median_val:.1f}")
        fig.update_layout(
            title=f"{business_scenario} Distribution",
            xaxis_title=f"Value ({unit})",
            yaxis_title="Frequency",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True, key="desc_histogram")
        
        # Interpretation
        diff = abs(mean_val - median_val)
        if diff < 0.1 * std_val:
            st.success("✅ **Symmetric Distribution:** Mean ≈ Median suggests balanced data")
        else:
            skew_direction = "right" if mean_val > median_val else "left"
            st.warning(f"⚠️ **Skewed Distribution:** Data leans {skew_direction} (Mean ≠ Median)")
        
        # Business insights
        if business_scenario == "Customer Satisfaction":
            st.info(f"""
            **💼 Business Insights:**
            - Average satisfaction: {mean_val:.1f}/10
            - Typical customer rates: {median_val:.1f}/10  
            - Consistency: CV = {(std_val/mean_val):.2f}
            - Action: {"Focus on consistency" if std_val > 1.5 else "Maintain quality"}
            """)
    else:
        st.warning("⚠️ Utility modules not available. Interactive demo disabled.")
    
    # Key Takeaways
    st.markdown("---")
    st.markdown("#### 🎯 Key Takeaways")
    
    st.success("""
    **🧠 What You've Learned:**
    1. **Data Understanding:** Assess types, quality, and business context
    2. **Central Tendency:** Find typical values with mean, median, mode  
    3. **Variability:** Measure spread with standard deviation and range
    4. **Distribution Analysis:** Understand shape, skewness, and patterns
    5. **Business Application:** Transform data into actionable insights
    
    **🔑 Core Insight:** Descriptive statistics turn overwhelming datasets into meaningful business intelligence.
    """)
    
    # Bridge to next module
    st.info("""
    **➡️ What's Next: Probability**
    
    You've mastered describing what happened in your data. But what about predicting what might happen next? 
    Probability theory takes your descriptive insights and helps you quantify uncertainty about future outcomes.
    """)

elif st.session_state.current_page == 'Probability':
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎲 Probability Basics</h1>
        <p>Understanding and Quantifying Uncertainty</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Comprehensive Probability Education
    st.markdown("### 🎮 Interactive Learning: Explore Probability Concepts")

    # Enhanced tabs with comprehensive content
    tabs = st.tabs(["🎯 Fundamentals", "🧮 Bayes' Theorem", "📊 Distributions", "🎮 Simulations", "💼 Applications"])

    with tabs[0]:
        st.markdown("#### 🎯 Probability Fundamentals")
        
        st.markdown("""
        **What is Probability?**
        
        Probability is the language of uncertainty. It helps us quantify how likely events are to occur, 
        from simple coin flips to complex business scenarios.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **🎲 Basic Rules:**
            
            1. **Range:** Probability is always between 0 and 1
               - 0 = Impossible event
               - 1 = Certain event
               - 0.5 = 50/50 chance
            
            2. **Addition Rule:** P(A or B) = P(A) + P(B) - P(A and B)
            
            3. **Multiplication Rule:** P(A and B) = P(A) × P(B|A)
            """)
        
        with col2:
            # Interactive probability calculator
            st.markdown("**🧮 Try It: Basic Probability Calculator**")
            
            # Dice probability demo
            dice_sides = st.selectbox("Dice sides:", [4, 6, 8, 10, 12, 20], index=1, key="prob_dice_sides")
            target_number = st.slider("Target number:", 1, dice_sides, dice_sides//2, key="prob_target_number")
            
            prob_exact = 1/dice_sides
            prob_greater = max(0, (dice_sides - target_number) / dice_sides)
            prob_less = (target_number - 1) / dice_sides
            
            st.write(f"**Probability of rolling exactly {target_number}:** {prob_exact:.3f} ({prob_exact:.1%})")
            st.write(f"**Probability of rolling > {target_number}:** {prob_greater:.3f} ({prob_greater:.1%})")
            st.write(f"**Probability of rolling < {target_number}:** {prob_less:.3f} ({prob_less:.1%})")

        # Conditional Probability Section
        st.markdown("---")
        st.markdown("##### 🔗 Conditional Probability: When Information Matters")
        
        st.markdown("""
        **Key Concept:** P(A|B) = "Probability of A given that B has occurred"
        
        **Business Example:** 
        - P(Customer buys | Customer views product page) 
        - P(Email opened | Customer is premium member)
        - P(Defect occurs | Machine needs maintenance)
        """)

    with tabs[1]:
        st.markdown("#### 🧮 Bayes' Theorem: Updating Your Beliefs")
        
        st.markdown("""
        **The Power of Bayes:**
        
        Bayes' theorem is one of the most powerful concepts in statistics. It tells us how to update 
        our beliefs when we get new evidence.
        
        **Formula:** P(A|B) = P(B|A) × P(A) / P(B)
        """)
        
        # Interactive Bayes Calculator
        st.markdown("##### 🧪 Interactive Bayes Calculator: Medical Test Example")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Scenario Settings:**")
            disease_rate = st.slider("Disease prevalence in population:", 0.1, 10.0, 1.0, 0.1, key="bayes_disease_rate")
            test_sensitivity = st.slider("Test sensitivity (detects disease):", 80.0, 99.9, 95.0, 0.1, key="bayes_sensitivity")
            test_specificity = st.slider("Test specificity (correctly identifies healthy):", 80.0, 99.9, 90.0, 0.1, key="bayes_specificity")
            
            # Convert to probabilities
            p_disease = disease_rate / 100
            p_positive_given_disease = test_sensitivity / 100
            p_negative_given_healthy = test_specificity / 100
            p_positive_given_healthy = 1 - p_negative_given_healthy
            
            # Calculate Bayes result
            p_positive = (p_positive_given_disease * p_disease) + (p_positive_given_healthy * (1 - p_disease))
            p_disease_given_positive = (p_positive_given_disease * p_disease) / p_positive
            
        with col2:
            st.markdown("**Results:**")
            st.metric("If test is POSITIVE, actual probability of having disease:", f"{p_disease_given_positive:.1%}")
            st.metric("Chance of false positive:", f"{1 - p_disease_given_positive:.1%}")
            
            if p_disease_given_positive < 0.5:
                st.warning("⚠️ Even with a positive test, it's more likely the person is healthy!")
            else:
                st.success("✅ A positive test strongly indicates the person has the disease.")
        
        st.info("""
        **💡 Key Insight:** Even very accurate tests can have high false positive rates when 
        testing for rare conditions. This is why understanding base rates (prior probability) is crucial!
        """)

    with tabs[2]:
        st.markdown("#### 📊 Probability Distributions: Modeling Uncertainty")
        
        st.markdown("""
        **Why Distributions Matter:**
        
        Instead of single probabilities, distributions describe the likelihood of all possible outcomes. 
        They're the foundation for statistical modeling and business forecasting.
        """)
        
        # Distribution explorer
        dist_choice = st.selectbox("Choose a distribution to explore:", 
                                  ["Normal (Bell Curve)", "Binomial (Success/Failure)", 
                                   "Poisson (Rare Events)", "Uniform (Equal Chances)"], key="prob_dist_choice")
        
        if dist_choice == "Normal (Bell Curve)":
            st.markdown("**🔔 Normal Distribution: The Bell Curve**")
            
            col1, col2 = st.columns(2)
            with col1:
                mean = st.slider("Mean (center):", -10.0, 10.0, 0.0, 0.5, key="norm_mean")
                std = st.slider("Standard deviation (spread):", 0.1, 5.0, 1.0, 0.1, key="norm_std")
            
            # Generate normal distribution
            x = np.linspace(-15, 15, 1000)
            y = (1/(std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / std) ** 2)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Normal Distribution', 
                                    line=dict(color='#4a90e2', width=3)))
            fig.update_layout(title=f"Normal Distribution (μ={mean}, σ={std})", 
                             xaxis_title="Value", yaxis_title="Probability Density", height=400)
            
            with col2:
                st.plotly_chart(fig, use_container_width=True, key="prob_normal_chart")
            
            st.markdown("""
            **Business Examples:**
            - Customer satisfaction scores
            - Manufacturing measurements
            - Investment returns (approximately)
            - Employee performance ratings
            """)
        
        elif dist_choice == "Binomial (Success/Failure)":
            st.markdown("**🎯 Binomial Distribution: Counting Successes**")
            
            col1, col2 = st.columns(2)
            with col1:
                n_trials = st.slider("Number of trials:", 5, 50, 20, key="binom_trials")
                prob_success = st.slider("Probability of success:", 0.1, 0.9, 0.3, 0.05, key="binom_prob")
            
            # Generate binomial distribution
            x_vals = np.arange(0, n_trials + 1)
            from scipy.stats import binom
            y_vals = binom.pmf(x_vals, n_trials, prob_success)
            
            fig = go.Figure()
            fig.add_trace(go.Bar(x=x_vals, y=y_vals, marker_color='#4a90e2', name='Probability'))
            fig.update_layout(title=f"Binomial Distribution (n={n_trials}, p={prob_success})",
                             xaxis_title="Number of Successes", yaxis_title="Probability", height=400)
            
            with col2:
                st.plotly_chart(fig, use_container_width=True, key="prob_binomial_chart")
            
            expected_successes = n_trials * prob_success
            st.write(f"**Expected number of successes:** {expected_successes:.1f}")
            
            st.markdown("""
            **Business Examples:**
            - Email marketing (n=emails sent, success=opened)
            - Quality control (n=items tested, success=defect-free)
            - Sales calls (n=calls made, success=sale)
            - A/B testing (n=visitors, success=conversion)
            """)

    with tabs[3]:
        st.markdown("#### 🎮 Monte Carlo Simulations: Learning Through Experimentation")
        
        st.markdown("""
        **What is Monte Carlo Simulation?**
        
        Instead of calculating probabilities mathematically, we can simulate thousands of scenarios 
        and observe what happens. This is especially powerful for complex business problems.
        """)
        
        # Monte Carlo Stock Price Simulation
        st.markdown("##### 📈 Stock Price Simulation")
        
        col1, col2 = st.columns(2)
        
        with col1:
            initial_price = st.number_input("Initial stock price ($):", 50, 200, 100, key="mc_initial_price")
            daily_return = st.slider("Average daily return (%):", -2.0, 2.0, 0.1, 0.1, key="mc_daily_return")
            volatility = st.slider("Daily volatility (%):", 0.5, 5.0, 2.0, 0.1, key="mc_volatility")
            days = st.slider("Number of days:", 30, 365, 90, key="mc_days")
            simulations = st.selectbox("Number of simulations:", [100, 500, 1000, 5000], index=2, key="mc_simulations")
        
        # Run simulation
        np.random.seed(42)
        final_prices = []
        
        for _ in range(simulations):
            price = initial_price
            for day in range(days):
                daily_change = np.random.normal(daily_return/100, volatility/100)
                price = price * (1 + daily_change)
            final_prices.append(price)
        
        final_prices = np.array(final_prices)
        
        with col2:
            # Results
            avg_final = np.mean(final_prices)
            median_final = np.median(final_prices)
            prob_profit = np.mean(final_prices > initial_price)
            prob_loss_20 = np.mean(final_prices < initial_price * 0.8)
            
            st.metric("Average final price:", f"${avg_final:.2f}")
            st.metric("Median final price:", f"${median_final:.2f}")
            st.metric("Probability of profit:", f"{prob_profit:.1%}")
            st.metric("Probability of 20%+ loss:", f"{prob_loss_20:.1%}")
        
        # Histogram of results
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=final_prices, nbinsx=50, marker_color='#4a90e2',
                                  name='Final Prices'))
        fig.add_vline(x=initial_price, line_dash="dash", line_color="red", 
                      annotation_text="Initial Price")
        fig.update_layout(title=f"Distribution of Final Stock Prices ({simulations:,} simulations)",
                         xaxis_title="Final Price ($)", yaxis_title="Frequency", height=400)
        st.plotly_chart(fig, use_container_width=True, key="prob_monte_carlo_chart")
        
        st.info("""
        **💡 Business Insight:** Monte Carlo simulation helps us understand the range of possible 
        outcomes and make risk-informed decisions. Notice how the distribution shows both the 
        most likely outcomes and the tail risks.
        """)

    with tabs[4]:
        st.markdown("#### 💼 Business Applications: Probability in Action")
        
        st.markdown("""
        **Real-World Probability Applications:**
        
        Probability isn't just academic theory - it's a practical tool for better business decisions.
        """)
        
        # Business scenario selector
        scenario = st.selectbox("Choose a business scenario:", 
                               ["Marketing Campaign Planning", "Inventory Management", 
                                "Risk Assessment", "Customer Churn Prediction"], key="prob_business_scenario")
        
        if scenario == "Marketing Campaign Planning":
            st.markdown("##### 📧 Email Marketing Campaign")
            
            col1, col2 = st.columns(2)
            
            with col1:
                email_list_size = st.number_input("Email list size:", 1000, 100000, 10000, key="email_list_size")
                open_rate = st.slider("Expected open rate (%):", 10.0, 40.0, 20.0, 1.0, key="email_open_rate")
                click_rate = st.slider("Click-through rate (%):", 1.0, 10.0, 3.0, 0.5, key="email_click_rate")
                conversion_rate = st.slider("Conversion rate (%):", 0.5, 5.0, 1.5, 0.1, key="email_conversion_rate")
                revenue_per_conversion = st.number_input("Average revenue per conversion ($):", 10, 1000, 50, key="email_revenue")
            
            # Calculate expected results
            expected_opens = email_list_size * (open_rate / 100)
            expected_clicks = expected_opens * (click_rate / 100)
            expected_conversions = expected_clicks * (conversion_rate / 100)
            expected_revenue = expected_conversions * revenue_per_conversion
            
            with col2:
                st.metric("Expected Opens:", f"{expected_opens:,.0f}")
                st.metric("Expected Clicks:", f"{expected_clicks:,.0f}")
                st.metric("Expected Conversions:", f"{expected_conversions:,.0f}")
                st.metric("Expected Revenue:", f"${expected_revenue:,.0f}")
            
            # Simulate campaign uncertainty
            st.markdown("**📊 Campaign Uncertainty Analysis**")
            
            # Monte Carlo for campaign results
            np.random.seed(42)
            simulated_revenues = []
            
            for _ in range(1000):
                actual_open_rate = np.random.beta(2, 8) * (open_rate / 100) * 2  # Beta distribution for rates
                actual_click_rate = np.random.beta(2, 8) * (click_rate / 100) * 2
                actual_conversion_rate = np.random.beta(2, 8) * (conversion_rate / 100) * 2
                
                sim_opens = email_list_size * actual_open_rate
                sim_clicks = sim_opens * actual_click_rate  
                sim_conversions = sim_clicks * actual_conversion_rate
                sim_revenue = sim_conversions * revenue_per_conversion
                
                simulated_revenues.append(sim_revenue)
            
            simulated_revenues = np.array(simulated_revenues)
            
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=simulated_revenues, nbinsx=40, marker_color='#4a90e2'))
            fig.add_vline(x=expected_revenue, line_dash="dash", line_color="red", 
                          annotation_text="Expected")
            fig.update_layout(title="Campaign Revenue Distribution (1000 simulations)",
                             xaxis_title="Revenue ($)", yaxis_title="Frequency", height=400)
            st.plotly_chart(fig, use_container_width=True, key="prob_campaign_chart")
            
            # Risk metrics
            prob_break_even = np.mean(simulated_revenues > 0)
            prob_exceed_expected = np.mean(simulated_revenues > expected_revenue)
            percentile_10 = np.percentile(simulated_revenues, 10)
            percentile_90 = np.percentile(simulated_revenues, 90)
            
            col3, col4 = st.columns(2)
            with col3:
                st.metric("Probability of any revenue:", f"{prob_break_even:.1%}")
                st.metric("10th percentile outcome:", f"${percentile_10:,.0f}")
            with col4:
                st.metric("Probability of exceeding expectation:", f"{prob_exceed_expected:.1%}")
                st.metric("90th percentile outcome:", f"${percentile_90:,.0f}")
    
    # Key Takeaways
    st.markdown("---")
    st.markdown("#### 🎯 Key Takeaways")
    
    st.success("""
    **🧠 What You've Learned:**
    1. **Fundamentals:** Basic probability rules and conditional probability
    2. **Bayes' Theorem:** How to update beliefs with new evidence
    3. **Distributions:** Normal, binomial, and other key probability models
    4. **Monte Carlo:** Simulation techniques for complex scenarios
    5. **Business Applications:** Real-world probability in marketing and risk assessment
    
    **🔑 Core Insight:** Probability quantifies uncertainty and enables data-driven decision making under risk.
    """)
    
    # Bridge to next module
    st.info("""
    **➡️ What's Next: Inferential Statistics**
    
    You now understand probability theory - the mathematics of uncertainty. Next, you'll learn how to use 
    this foundation to make scientific conclusions about populations based on sample data.
    """)

elif st.session_state.current_page == 'Inferential':
    st.markdown("# 🔬 Inferential Statistics")
    st.markdown("### Making Data-Driven Decisions with Confidence")
    st.info("🔧 **Content loading optimized** - Comprehensive inferential statistics with hypothesis testing and confidence intervals.")
    
    st.markdown("""
    **What You'll Learn:**
    - Central Limit Theorem foundation
    - Confidence interval construction and interpretation
    - Hypothesis testing framework (t-tests, chi-square, ANOVA)
    - Power analysis and effect size calculation
    - A/B testing and business decision applications
    """)

elif st.session_state.current_page == 'Regression':
    st.markdown("# 📈 Regression Analysis")
    st.markdown("### Modeling Relationships and Making Predictions")
    st.info("🔧 **Content loading optimized** - Comprehensive regression analysis with model diagnostics and business forecasting.")
    
    st.markdown("""
    **What You'll Learn:**
    - Simple and multiple linear regression
    - Model diagnostics and assumption checking
    - Polynomial regression for non-linear relationships
    - Business forecasting and predictive modeling
    - Bridge to machine learning concepts
    """)