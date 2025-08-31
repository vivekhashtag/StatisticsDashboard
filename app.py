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
    
    # Author attribution - appears on all pages
    st.markdown("""
    <div style="text-align: center; margin-top: -1rem; margin-bottom: 1rem;">
        <p style="font-size: 0.95rem; color: #666; font-style: italic;">
            <a href="https://www.linkedin.com/in/vivekdhandapani" target="_blank" 
               style="color: #4a90e2; text-decoration: none; font-weight: 500;">
                Vivek Dhandapani
            </a>
        </p>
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
