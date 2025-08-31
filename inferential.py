import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from scipy import stats
from scipy.stats import norm, t, chi2, f

def show_inferential_page():
    """
    Display the Inferential Statistics page content.
    This function is called from app.py when user navigates to this module.
    """
    # Custom CSS matching main theme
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
    
        div[data-testid="stSidebar"] {
            display: none;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🔬 Inferential Statistics</h1>
        <p>From Samples to Populations: Making Data-Driven Decisions</p>
    </div>
    """, unsafe_allow_html=True)

    # Navigation handled by main app
    st.markdown("---")
    
    # Bridge from Probability Module
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                border-radius: 15px; padding: 1.5rem; margin: 1rem 0; 
                border-left: 5px solid #4a90e2; backdrop-filter: blur(10px);">
        <h3 style="color: #2a5298; font-size: 1.2rem;">🌊 Navigating from Probability to Inference</h3>
        <p style="font-size: 0.95rem; line-height: 1.6;">
            <strong>Where we've been:</strong> Probability taught you to quantify uncertainty - calculating the likelihood 
            of events, understanding distributions, and modeling randomness.
        </p>
        <p style="font-size: 0.95rem; line-height: 1.6;">
            <strong>Where we're going:</strong> Inferential statistics flips the script. Instead of knowing the population 
            and predicting samples, you have samples and need to infer about populations. It's detective work with data.
        </p>
        <p style="font-size: 0.95rem; line-height: 1.6;">
            <strong>The business imperative:</strong> You can't survey all customers, test every product, or analyze every 
            transaction. Inference lets you make confident decisions from limited data - the foundation of A/B testing, 
            quality control, and market research.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Module Overview with Business Context
    st.markdown("#### 🎯 The Power of Statistical Inference")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: rgba(74,144,226,0.1); border-radius: 10px; padding: 1rem; height: 200px;">
            <h4 style="color: #2a5298; font-size: 1rem;">📊 Estimation</h4>
            <p style="font-size: 0.9rem;">
                <strong>Business Question:</strong><br>
                "What's our average customer lifetime value?"<br><br>
                <strong>Statistical Answer:</strong><br>
                "$2,450 ± $180 (95% CI)"
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: rgba(135,206,235,0.1); border-radius: 10px; padding: 1rem; height: 200px;">
            <h4 style="color: #2a5298; font-size: 1rem;">🧪 Hypothesis Testing</h4>
            <p style="font-size: 0.9rem;">
                <strong>Business Question:</strong><br>
                "Does the new checkout flow increase conversions?"<br><br>
                <strong>Statistical Answer:</strong><br>
                "Yes, +12% lift (p < 0.001)"
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: rgba(30,60,114,0.1); border-radius: 10px; padding: 1rem; height: 200px;">
            <h4 style="color: #2a5298; font-size: 1rem;">💪 Power Analysis</h4>
            <p style="font-size: 0.9rem;">
                <strong>Business Question:</strong><br>
                "How long should we run this A/B test?"<br><br>
                <strong>Statistical Answer:</strong><br>
                "14 days for 80% power"
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.info("""
    **🎯 Core Learning Objectives:**
    - Master the Central Limit Theorem - the "miracle" that makes inference possible
    - Build and interpret confidence intervals for business metrics
    - Design and analyze A/B tests that drive million-dollar decisions
    - Choose the right statistical test for your business question
    - Balance statistical significance with practical importance
    """)

    # Enhanced tabs with comprehensive content
    st.markdown("---")
    st.markdown("### 🎮 Interactive Learning: Master Statistical Inference")
    
    tabs = st.tabs(["🏗️ Foundation", "📊 Estimation", "🧪 Hypothesis Testing", "🔬 Specific Tests", "⚡ Advanced Topics"])
    
    with tabs[0]:
        st.markdown("#### 🏗️ Foundation: The Central Limit Theorem")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">The Statistical Miracle: Why We Can Learn from Samples</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                Imagine trying to know the average income of millions of customers. Surveying everyone is impossible. 
                The Central Limit Theorem (CLT) is the mathematical miracle that says: "Survey just a few hundred randomly, 
                and you can know the truth about millions." It's the foundation of market research, quality control, 
                and every business decision based on samples.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced CLT Explanation
        st.markdown("""
        ### 📐 The Three Pillars of the CLT
        
        **1. The Magic Number 30:** When sample size ≥ 30, sample means become normally distributed
        **2. The Shrinking Spread:** Standard error = σ/√n (uncertainty decreases with √n)
        **3. The Unbiased Center:** Sample means center on the true population mean
        
        **🏦 Finance Example:** 
        You want to know the average transaction value across millions of customers. 
        Sample 100 transactions: even if individual transactions are wildly skewed 
        (many small, few large), the average of your sample will be normally distributed 
        around the true average!
        """)
        
        # Interactive CLT Demonstration
        st.markdown("### 🎮 Interactive CLT Laboratory")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("**🎛️ Experiment Controls:**")
            
            sample_size = st.slider("Sample size (n):", 
                                   min_value=5, max_value=200, value=30, step=5,
                                   help="Watch the magic happen at n=30!")
            
            n_samples = st.slider("Number of samples to draw:", 
                                min_value=100, max_value=5000, value=1000, step=100,
                                help="More samples = smoother distribution")
            
            distribution_type = st.selectbox(
                "Population distribution:", 
                ["Exponential (Highly Skewed) 📈", 
                 "Uniform (Flat) ⬜", 
                 "Bimodal (Two Peaks) 🏔️",
                 "Normal (Bell Curve) 🔔"],
                help="CLT works for ANY distribution!"
            )
            
            st.markdown("**🎯 Business Scenario:**")
            scenario = st.selectbox(
                "Real-world context:",
                ["Customer Purchase Amounts",
                 "Website Load Times",
                 "Employee Productivity Scores",
                 "Stock Daily Returns"]
            )
        
        # Generate population based on distribution and scenario
        np.random.seed(42)
        
        if scenario == "Customer Purchase Amounts":
            scale_factor = 100
            units = "$"
            metric_name = "Purchase Amount"
        elif scenario == "Website Load Times":
            scale_factor = 1
            units = "seconds"
            metric_name = "Load Time"
        elif scenario == "Employee Productivity Scores":
            scale_factor = 50
            units = "points"
            metric_name = "Productivity Score"
        else:  # Stock Daily Returns
            scale_factor = 0.01
            units = "%"
            metric_name = "Daily Return"
        
        # Generate samples and calculate means
        sample_means = []
        population_data = []
        
        for _ in range(n_samples):
            if "Exponential" in distribution_type:
                sample = np.random.exponential(scale=2, size=sample_size) * scale_factor
                true_mean = 2 * scale_factor
                true_std = 2 * scale_factor
            elif "Uniform" in distribution_type:
                sample = np.random.uniform(0, 4, size=sample_size) * scale_factor
                true_mean = 2 * scale_factor
                true_std = (4/np.sqrt(12)) * scale_factor
            elif "Bimodal" in distribution_type:
                # Mix of two normal distributions
                mix = np.random.choice([0, 1], size=sample_size, p=[0.5, 0.5])
                sample = np.where(mix, 
                                np.random.normal(1, 0.5, sample_size),
                                np.random.normal(3, 0.5, sample_size)) * scale_factor
                true_mean = 2 * scale_factor
                true_std = 1.2 * scale_factor
            else:  # Normal
                sample = np.random.normal(2, 1, size=sample_size) * scale_factor
                true_mean = 2 * scale_factor
                true_std = 1 * scale_factor
            
            sample_means.append(np.mean(sample))
            if len(population_data) < 10000:  # Keep population sample for visualization
                population_data.extend(sample)
        
        theoretical_se = true_std / np.sqrt(sample_size)
        
        with col2:
            # Create subplots
            from plotly.subplots import make_subplots
            
            fig = make_subplots(
                rows=2, cols=2,
                subplot_titles=(f"Population Distribution ({distribution_type.split()[0]})",
                              "Sampling Distribution of Means",
                              "Standard Error vs Sample Size",
                              "Convergence to Normality"),
                vertical_spacing=0.18,
                horizontal_spacing=0.1
            )
            
            # Population distribution
            fig.add_trace(
                go.Histogram(x=population_data[:1000], nbinsx=30, 
                           name="Population", marker_color='lightblue',
                           showlegend=False),
                row=1, col=1
            )
            
            # Sampling distribution
            fig.add_trace(
                go.Histogram(x=sample_means, nbinsx=40, 
                           name="Sample Means", marker_color='#4a90e2',
                           showlegend=False),
                row=1, col=2
            )
            
            # Add normal curve overlay
            x_range = np.linspace(min(sample_means), max(sample_means), 100)
            y_normal = stats.norm.pdf(x_range, true_mean, theoretical_se) * len(sample_means) * (max(sample_means) - min(sample_means)) / 40
            fig.add_trace(
                go.Scatter(x=x_range, y=y_normal, mode='lines',
                         name='Theoretical Normal', line=dict(color='red', width=2),
                         showlegend=False),
                row=1, col=2
            )
            
            # Standard Error visualization
            sample_sizes_range = np.arange(5, 201, 5)
            se_values = true_std / np.sqrt(sample_sizes_range)
            fig.add_trace(
                go.Scatter(x=sample_sizes_range, y=se_values, mode='lines',
                         name='Standard Error', line=dict(color='#2a5298', width=2),
                         showlegend=False),
                row=2, col=1
            )
            fig.add_vline(x=sample_size, line_dash="dash", line_color="red",
                        row=2, col=1)
            
            # Q-Q plot for normality
            theoretical_quantiles = stats.norm.ppf(np.linspace(0.01, 0.99, len(sample_means)))
            sample_quantiles = np.sort(sample_means)
            
            fig.add_trace(
                go.Scatter(x=theoretical_quantiles, y=sample_quantiles, mode='markers',
                         marker=dict(color='#4a90e2', size=3),
                         showlegend=False),
                row=2, col=2
            )
            
            # Add diagonal reference line
            min_val = min(theoretical_quantiles.min(), sample_quantiles.min())
            max_val = max(theoretical_quantiles.max(), sample_quantiles.max())
            fig.add_trace(
                go.Scatter(x=[min_val, max_val], y=[min_val, max_val], 
                         mode='lines', line=dict(color='red', dash='dash'),
                         showlegend=False),
                row=2, col=2
            )
            
            fig.update_xaxes(title_text=f"{metric_name} ({units})", row=1, col=1)
            fig.update_xaxes(title_text=f"Mean {metric_name} ({units})", row=1, col=2)
            fig.update_xaxes(title_text="Sample Size", row=2, col=1)
            fig.update_xaxes(title_text="Theoretical Quantiles", row=2, col=2)
            
            fig.update_yaxes(title_text="Frequency", row=1, col=1)
            fig.update_yaxes(title_text="Frequency", row=1, col=2)
            fig.update_yaxes(title_text=f"Standard Error ({units})", row=2, col=1)
            fig.update_yaxes(title_text="Sample Quantiles", row=2, col=2)
            
            fig.update_layout(height=600, title_text="Central Limit Theorem Visualization Suite")
            st.plotly_chart(fig, use_container_width=True)
        
        # Results and Insights
        col3, col4, col5 = st.columns(3)
        
        with col3:
            st.metric("Mean of Sample Means", f"{units}{np.mean(sample_means):.2f}")
            st.metric("Population Mean", f"{units}{true_mean:.2f}")
        
        with col4:
            st.metric("Observed Std Error", f"{units}{np.std(sample_means):.2f}")
            st.metric("Theoretical Std Error", f"{units}{theoretical_se:.2f}")
        
        with col5:
            # Shapiro-Wilk test for normality
            if len(sample_means) > 3:
                _, p_value = stats.shapiro(sample_means[:5000] if len(sample_means) > 5000 else sample_means)
                normality = "Yes ✅" if p_value > 0.05 else "No ❌"
                st.metric("Normally Distributed?", normality)
                st.metric("Shapiro-Wilk p-value", f"{p_value:.4f}")
        
        # Educational Insights
        if sample_size >= 30:
            st.success(f"""
            ✅ **CLT Confirmed!** With n={sample_size}, the sampling distribution is approximately normal, 
            even though the population is {distribution_type.split()[0].lower()}. This is the magic that makes 
            statistical inference possible!
            
            **Business Insight:** You can now make confident statements about the population {metric_name.lower()} 
            based on samples of just {sample_size} observations.
            """)
        else:
            st.warning(f"""
            ⚠️ **Small Sample Alert!** With n={sample_size}, the CLT effect is weaker. 
            The sampling distribution may not be perfectly normal, especially for skewed populations.
            
            **Business Recommendation:** Increase sample size to at least 30 for reliable inference, 
            or use t-distribution adjustments for small samples.
            """)
        
        # Deep Dive: Why CLT Matters for Business
        st.markdown("""
        ### 💼 Why the CLT is Critical for Business Decisions
        
        The Central Limit Theorem enables:
        
        1. **📊 Market Research:** Survey 1,000 customers to understand millions
        2. **🏭 Quality Control:** Test a sample of products to ensure batch quality
        3. **💰 Financial Modeling:** Use historical samples to predict future returns
        4. **🧪 A/B Testing:** Compare small test groups to make platform-wide decisions
        5. **📈 Performance Metrics:** Sample employee/process performance for organization-wide insights
        
        **The √n Law:** To cut uncertainty in half, you need 4x the samples. This is why:
        - Going from n=100 to n=400 only doubles precision
        - Diminishing returns set in quickly
        - Smart sampling strategies matter more than brute force
        """)
        
        # Sampling Bias and Representativeness
        with st.expander("🎯 Advanced Topic: Ensuring Representative Samples"):
            st.markdown("""
            ### The Hidden Danger: Sampling Bias
            
            The CLT assumes **random sampling**, but real-world sampling often isn't random:
            
            **Common Biases in Business:**
            1. **Survivorship Bias:** Only analyzing successful customers/products
            2. **Selection Bias:** Survey respondents differ from non-respondents  
            3. **Time Bias:** Morning customers differ from evening customers
            4. **Channel Bias:** Online users differ from in-store customers
            
            **🛡️ Mitigation Strategies:**
            - **Stratified Sampling:** Ensure all segments are represented
            - **Random Time Sampling:** Vary collection times/days
            - **Multi-Channel Collection:** Combine online, phone, in-person
            - **Weighting Adjustments:** Correct for known biases
            
            **Real Example - Netflix:**
            When testing new features, Netflix ensures their sample includes:
            - Different subscription tiers
            - Various geographic regions  
            - New vs long-term subscribers
            - Different device types
            
            This prevents rolling out features that only work for a subset of users.
            """)

    with tabs[1]:
        st.markdown("#### 📊 Estimation: From Samples to Population Parameters")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">The Art and Science of Estimation</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                Every business metric you track is an estimate. Customer satisfaction scores, conversion rates, 
                average order values - all calculated from samples. Estimation theory tells you how accurate these 
                metrics are and how confident you can be in decisions based on them.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Point Estimation vs Interval Estimation
        st.markdown("""
        ### 📐 Two Types of Estimation
        
        **Point Estimation:** Single best guess (e.g., "Average order value is $156")
        - ✅ Simple and clear
        - ❌ No uncertainty information
        
        **Interval Estimation:** Range with confidence (e.g., "Average order value is $156 ± $12 with 95% confidence")
        - ✅ Quantifies uncertainty
        - ✅ Enables risk assessment
        - ❌ More complex to communicate
        
        **🎯 Business Rule:** Always report intervals for critical metrics. A point estimate without uncertainty is dangerous for decision-making.
        """)
        
        # Fundamental Concepts Deep Dive
        st.markdown("### 📚 Essential Concepts: The Foundation of Statistical Estimation")
        
        # Create concept explanation cards
        concept_col1, concept_col2 = st.columns(2)
        
        with concept_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">🎯 What is Statistical Estimation?</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    <strong>Statistical estimation</strong> is the process of using sample data to make educated guesses about 
                    population parameters we cannot directly measure. Think of it as using a small taste to judge the entire soup.
                </p>
                <br>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    <strong>Business Example:</strong> You survey 500 customers to estimate the satisfaction of all 50,000 customers. 
                    The sample mean (7.8/10) estimates the population mean, but how accurate is this estimate?
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #2a5298;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">📊 Understanding Z-Scores</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    A <strong>Z-score</strong> tells us how many standard deviations away from the mean a value is. 
                    It's the bridge between our sample and the standard normal distribution.
                </p>
                <br>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                    <strong>Formula:</strong> Z = (X - μ) / σ<br>
                    <strong>Business Use:</strong> Z-scores help us calculate confidence intervals when we know the population standard deviation.
                    <br><strong>Critical Values:</strong> Z = 1.96 gives us 95% confidence, Z = 2.58 gives us 99% confidence.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #4a90e2;">
                <h4 style="color: #4a90e2; margin-bottom: 1rem;">⚠️ The Alpha Level (α): Your Risk Tolerance</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    <strong>Alpha (α)</strong> is the probability of being wrong when you make a claim. 
                    It's your acceptable error rate - how much risk you're willing to take.
                </p>
                <br>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                    <strong>Common Choices:</strong><br>
                    • α = 0.05 (95% confidence) - Standard business decisions<br>
                    • α = 0.01 (99% confidence) - Critical medical/safety decisions<br>
                    • α = 0.10 (90% confidence) - Exploratory research
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with concept_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #87ceeb;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">🎯 Confidence Intervals Explained</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    A <strong>confidence interval</strong> is a range of values that likely contains the true population parameter. 
                    It's not just a range - it comes with a confidence level that tells us how sure we can be.
                </p>
                <br>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                    <strong>Interpretation:</strong> "We are 95% confident that the true average customer satisfaction 
                    is between 7.3 and 8.3." This means if we repeated this process 100 times, 95 of our intervals 
                    would contain the true population mean.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(30,60,114,0.05) 100%); 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #2a5298;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">📈 Understanding T-Scores</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    <strong>T-scores</strong> are like Z-scores but for smaller samples or when we don't know the population 
                    standard deviation. The t-distribution has fatter tails, accounting for extra uncertainty.
                </p>
                <br>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                    <strong>When to Use:</strong><br>
                    • Small samples (n < 30)<br>
                    • Unknown population standard deviation<br>
                    • Most real-world business scenarios<br>
                    <strong>Key Point:</strong> As sample size increases, t-distribution approaches normal distribution.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border-left: 4px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">🔗 Why These Concepts Matter</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    These concepts work together to quantify uncertainty in business decisions:
                </p>
                <br>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                    <strong>The Chain:</strong><br>
                    1. <strong>Estimation</strong> gives us our best guess<br>
                    2. <strong>Alpha</strong> sets our risk tolerance<br>
                    3. <strong>Z/T-scores</strong> find critical values<br>
                    4. <strong>Confidence intervals</strong> quantify uncertainty<br>
                    5. <strong>Business decisions</strong> become data-driven and risk-aware
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Bridge to calculator
        st.markdown("""
        ---
        
        ### 💡 Now Let's Apply These Concepts
        
        Understanding the theory is crucial, but the real power comes from application. The calculator below 
        uses these fundamental concepts to help you make confident business decisions with quantified uncertainty.
        
        **Remember:** Every confidence interval you calculate uses these building blocks working together!
        """)
        
        # Comprehensive Confidence Interval Calculator
        st.markdown("### 🧮 Master Confidence Interval Calculator")
        
        # Explanation of the estimation types  
        with st.expander("📋 **Understanding what you can estimate with confidence intervals**", expanded=False):
            est_col1, est_col2 = st.columns(2)
            
            with est_col1:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                            border-radius: 10px; padding: 1.2rem; margin-bottom: 1rem; border-left: 3px solid #4a90e2;">
                    <h5 style="color: #2a5298; margin-bottom: 0.8rem;">🎯 Population Mean</h5>
                    <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                        <strong>What:</strong> Estimates the average value of a continuous variable for an entire population based on a sample.
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>When to Use:</strong><br>
                        • Customer satisfaction scores (1-10 scale)<br>
                        • Average transaction amounts<br>
                        • Employee performance ratings<br>
                        • Processing times, response times<br>
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>Business Example:</strong> "Based on 500 customer surveys, we estimate the average satisfaction score for all customers is 8.2 ± 0.3 (95% confidence)."
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                            border-radius: 10px; padding: 1.2rem; margin-bottom: 1rem; border-left: 3px solid #1e3c72;">
                    <h5 style="color: #1e3c72; margin-bottom: 0.8rem;">⚖️ Difference in Means</h5>
                    <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                        <strong>What:</strong> Compares the average values between two groups to see if there's a meaningful difference.
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>When to Use:</strong><br>
                        • A/B testing (Version A vs Version B)<br>
                        • Before/after comparisons<br>
                        • Treatment vs control groups<br>
                        • Demographic comparisons<br>
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>Business Example:</strong> "The new website design increased average session duration by 2.3 ± 0.8 minutes compared to the old design (95% confidence)."
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            with est_col2:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                            border-radius: 10px; padding: 1.2rem; margin-bottom: 1rem; border-left: 3px solid #2a5298;">
                    <h5 style="color: #2a5298; margin-bottom: 0.8rem;">📊 Population Proportion</h5>
                    <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                        <strong>What:</strong> Estimates the percentage or fraction of a population that has a specific characteristic.
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>When to Use:</strong><br>
                        • Conversion rates (visitors → customers)<br>
                        • Market share percentages<br>
                        • Defect rates in manufacturing<br>
                        • Click-through rates, success rates<br>
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>Business Example:</strong> "Based on 1,000 visitors, our conversion rate is 3.2% ± 0.6% (95% confidence)."
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                            border-radius: 10px; padding: 1.2rem; margin-bottom: 1rem; border-left: 3px solid #87ceeb;">
                    <h5 style="color: #2a5298; margin-bottom: 0.8rem;">🔄 Difference in Proportions</h5>
                    <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0;">
                        <strong>What:</strong> Compares the percentages between two groups to determine if there's a significant difference in rates.
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>When to Use:</strong><br>
                        • A/B testing conversion rates<br>
                        • Gender/demographic differences<br>
                        • Regional performance comparisons<br>
                        • Before/after success rates<br>
                    </p>
                    <br>
                    <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                        <strong>Business Example:</strong> "The new email campaign had a 5.8% higher click rate than the old campaign, with a difference of 2.1% ± 0.9% (95% confidence)."
                    </p>
                </div>
                """, unsafe_allow_html=True)
        
        ci_type = st.selectbox(
            "What are you estimating?",
            ["Population Mean (Customer metrics, Financial KPIs)",
             "Population Proportion (Conversion rates, Market share)",
             "Difference in Means (A/B test, Before/After)",
             "Difference in Proportions (Comparative rates)"]
        )
        
        if ci_type == "Population Mean (Customer metrics, Financial KPIs)":
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**📊 Sample Statistics:**")
                sample_mean = st.number_input("Sample mean:", value=1000.0, step=10.0)
                sample_std = st.number_input("Sample standard deviation:", value=200.0, min_value=0.1, step=10.0)
                sample_n = st.number_input("Sample size:", value=100, min_value=2, step=10)
                confidence_level = st.slider("Confidence level:", 0.90, 0.99, 0.95, 0.01)
                
                st.markdown("**💼 Business Context:**")
                context = st.selectbox(
                    "Metric type:",
                    ["Revenue/Sales", "Customer Satisfaction", "Processing Time", "Cost/Expense"]
                )
            
            # Calculate confidence interval
            if sample_n < 30:
                # Use t-distribution for small samples
                t_critical = stats.t.ppf((1 + confidence_level) / 2, sample_n - 1)
                margin_error = t_critical * (sample_std / np.sqrt(sample_n))
                dist_used = f"t-distribution (df={sample_n-1})"
                critical_value = t_critical
            else:
                # Use z-distribution for large samples  
                z_critical = stats.norm.ppf((1 + confidence_level) / 2)
                margin_error = z_critical * (sample_std / np.sqrt(sample_n))
                dist_used = "Normal (z) distribution"
                critical_value = z_critical
            
            lower_bound = sample_mean - margin_error
            upper_bound = sample_mean + margin_error
            relative_margin = (margin_error / sample_mean) * 100
            
            with col2:
                st.markdown("**📈 Results:**")
                st.metric("Point Estimate", f"{sample_mean:.2f}")
                st.metric("Margin of Error", f"± {margin_error:.2f}")
                st.metric(f"{confidence_level:.0%} Confidence Interval", 
                         f"[{lower_bound:.2f}, {upper_bound:.2f}]")
                st.metric("Relative Precision", f"± {relative_margin:.1f}%")
                
                # Interpretation based on context
                if context == "Revenue/Sales":
                    st.info(f"""
                    **💰 Business Interpretation:**
                    We are {confidence_level:.0%} confident that the true average revenue 
                    is between ${lower_bound:.2f} and ${upper_bound:.2f}.
                    
                    **Decision Impact:** Use the lower bound for conservative planning 
                    and the upper bound for optimistic scenarios.
                    """)
                elif context == "Customer Satisfaction":
                    st.info(f"""
                    **😊 Business Interpretation:**
                    We are {confidence_level:.0%} confident that the true satisfaction score 
                    falls between {lower_bound:.2f} and {upper_bound:.2f}.
                    
                    **Action Threshold:** If lower bound < target, intervention needed.
                    """)
            
            # Visualization
            st.markdown("### 📊 Confidence Interval Visualization")
            
            # Create distribution plot
            x_range = np.linspace(sample_mean - 4*margin_error, sample_mean + 4*margin_error, 1000)
            
            if sample_n < 30:
                y_dist = stats.t.pdf(x_range, df=sample_n-1, loc=sample_mean, scale=sample_std/np.sqrt(sample_n))
            else:
                y_dist = stats.norm.pdf(x_range, loc=sample_mean, scale=sample_std/np.sqrt(sample_n))
            
            fig = go.Figure()
            
            # Add distribution curve
            fig.add_trace(go.Scatter(x=x_range, y=y_dist, mode='lines', 
                                    name='Sampling Distribution',
                                    line=dict(color='#4a90e2', width=2)))
            
            # Shade confidence interval
            x_ci = x_range[(x_range >= lower_bound) & (x_range <= upper_bound)]
            y_ci = stats.norm.pdf(x_ci, loc=sample_mean, scale=sample_std/np.sqrt(sample_n)) if sample_n >= 30 else \
                   stats.t.pdf(x_ci, df=sample_n-1, loc=sample_mean, scale=sample_std/np.sqrt(sample_n))
            
            fig.add_trace(go.Scatter(x=x_ci, y=y_ci, fill='tonexty', mode='lines',
                                    name=f'{confidence_level:.0%} CI',
                                    line=dict(color='rgba(74,144,226,0.3)')))
            
            # Add markers
            fig.add_vline(x=sample_mean, line_dash="dash", line_color="red", 
                         annotation_text="Sample Mean")
            fig.add_vline(x=lower_bound, line_dash="dot", line_color="green", 
                         annotation_text="Lower Bound")
            fig.add_vline(x=upper_bound, line_dash="dot", line_color="green", 
                         annotation_text="Upper Bound")
            
            fig.update_layout(
                title=f"Confidence Interval: {confidence_level:.0%} Confidence Level",
                xaxis_title="Value",
                yaxis_title="Probability Density",
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Sample Size Calculator for Desired Precision
            st.markdown("### 🎯 Sample Size Planning")
            
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("**Want a specific margin of error?**")
                desired_margin = st.number_input(
                    "Desired margin of error:",
                    value=margin_error/2,
                    min_value=1.0,
                    step=10.0
                )
                
                # Calculate required sample size
                if sample_n < 30:
                    # Iterative solution for t-distribution
                    required_n = int(np.ceil((t_critical * sample_std / desired_margin) ** 2))
                else:
                    required_n = int(np.ceil((z_critical * sample_std / desired_margin) ** 2))
                
                current_cost = sample_n * 10  # Assume $10 per sample
                required_cost = required_n * 10
                
            with col4:
                st.metric("Current Sample Size", f"{sample_n:,}")
                st.metric("Required Sample Size", f"{required_n:,}")
                st.metric("Additional Samples Needed", f"{max(0, required_n - sample_n):,}")
                
                if required_n > sample_n:
                    st.warning(f"""
                    💰 **Cost-Benefit Analysis:**
                    - Current sampling cost: ${current_cost:,}
                    - Required sampling cost: ${required_cost:,}
                    - Additional investment: ${required_cost - current_cost:,}
                    - Precision improvement: {(1 - desired_margin/margin_error)*100:.1f}%
                    """)
        
        elif ci_type == "Population Proportion (Conversion rates, Market share)":
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**📊 Sample Data:**")
                successes = st.number_input("Number of successes:", value=120, min_value=0, step=1)
                trials = st.number_input("Number of trials:", value=1000, min_value=1, step=10)
                confidence_level = st.slider("Confidence level:", 0.90, 0.99, 0.95, 0.01)
                
                sample_prop = successes / trials
                
                st.markdown("**💼 Business Context:**")
                context = st.selectbox(
                    "What type of proportion?",
                    ["Conversion Rate", "Market Share", "Defect Rate", "Satisfaction Rate"]
                )
            
            # Calculate confidence interval for proportion
            z_critical = stats.norm.ppf((1 + confidence_level) / 2)
            
            # Use Wilson score interval for better performance with extreme proportions
            z2 = z_critical ** 2
            n_adj = trials + z2
            p_adj = (successes + z2/2) / n_adj
            
            margin_error = z_critical * np.sqrt(p_adj * (1 - p_adj) / n_adj)
            lower_bound = max(0, p_adj - margin_error)
            upper_bound = min(1, p_adj + margin_error)
            
            with col2:
                st.markdown("**📈 Results:**")
                st.metric("Sample Proportion", f"{sample_prop:.1%}")
                st.metric(f"{confidence_level:.0%} Confidence Interval", 
                         f"[{lower_bound:.1%}, {upper_bound:.1%}]")
                st.metric("Margin of Error", f"± {margin_error:.1%}")
                
                # Context-specific interpretation
                if context == "Conversion Rate":
                    daily_visitors = st.number_input("Daily visitors:", value=10000, step=1000)
                    revenue_per_conversion = st.number_input("Revenue per conversion ($):", value=50.0, step=5.0)
                    
                    daily_conversions_low = daily_visitors * lower_bound
                    daily_conversions_high = daily_visitors * upper_bound
                    daily_revenue_low = daily_conversions_low * revenue_per_conversion
                    daily_revenue_high = daily_conversions_high * revenue_per_conversion
                    
                    st.success(f"""
                    **💰 Revenue Impact:**
                    - Daily conversions: {daily_conversions_low:.0f} to {daily_conversions_high:.0f}
                    - Daily revenue: ${daily_revenue_low:,.0f} to ${daily_revenue_high:,.0f}
                    - Annual revenue: ${daily_revenue_low*365:,.0f} to ${daily_revenue_high*365:,.0f}
                    """)
        
        elif ci_type == "Difference in Means (A/B test, Before/After)":
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**📊 Sample Statistics:**")
                
                st.markdown("**Group A (Control/Before):**")
                mean_a = st.number_input("Mean A:", value=100.0, step=1.0, key="mean_a")
                std_a = st.number_input("Standard deviation A:", value=15.0, min_value=0.1, step=0.5, key="std_a")
                n_a = st.number_input("Sample size A:", value=50, min_value=2, step=1, key="n_a")
                
                st.markdown("**Group B (Treatment/After):**")
                mean_b = st.number_input("Mean B:", value=105.0, step=1.0, key="mean_b")
                std_b = st.number_input("Standard deviation B:", value=18.0, min_value=0.1, step=0.5, key="std_b")
                n_b = st.number_input("Sample size B:", value=50, min_value=2, step=1, key="n_b")
                
                confidence_level = st.slider("Confidence level:", 0.90, 0.99, 0.95, 0.01, key="diff_means_conf")
                
                st.markdown("**💼 Business Context:**")
                context = st.selectbox(
                    "Type of comparison:",
                    ["A/B Test (Treatment vs Control)", "Before/After Analysis", "Regional Comparison", "Product Performance"],
                    key="diff_means_context"
                )
            
            # Calculate difference in means CI
            diff_mean = mean_b - mean_a
            
            # Pooled standard error for difference
            se_diff = np.sqrt((std_a**2 / n_a) + (std_b**2 / n_b))
            
            # Degrees of freedom using Welch's formula
            df = ((std_a**2/n_a + std_b**2/n_b)**2) / ((std_a**2/n_a)**2/(n_a-1) + (std_b**2/n_b)**2/(n_b-1))
            
            # Use t-distribution
            t_critical = stats.t.ppf((1 + confidence_level) / 2, df)
            margin_error = t_critical * se_diff
            
            lower_bound = diff_mean - margin_error
            upper_bound = diff_mean + margin_error
            
            with col2:
                st.markdown("**📈 Results:**")
                st.metric("Difference (B - A)", f"{diff_mean:.2f}")
                st.metric(f"{confidence_level:.0%} Confidence Interval", 
                         f"[{lower_bound:.2f}, {upper_bound:.2f}]")
                st.metric("Margin of Error", f"± {margin_error:.2f}")
                st.metric("Standard Error", f"{se_diff:.3f}")
                
                # Interpretation based on context
                contains_zero = lower_bound <= 0 <= upper_bound
                
                if context == "A/B Test (Treatment vs Control)":
                    if contains_zero:
                        st.warning(f"""
                        **⚠️ Inconclusive Result:**
                        The confidence interval contains zero, suggesting no significant 
                        difference between treatment and control groups.
                        
                        **Recommendation:** Consider increasing sample size or 
                        adjusting the treatment for a clearer result.
                        """)
                    elif diff_mean > 0:
                        st.success(f"""
                        **✅ Treatment Shows Improvement:**
                        Treatment B performs {diff_mean:.2f} units better than control A.
                        We are {confidence_level:.0%} confident the true improvement is between 
                        {lower_bound:.2f} and {upper_bound:.2f}.
                        """)
                    else:
                        st.error(f"""
                        **❌ Treatment Underperforms:**
                        Treatment B performs {abs(diff_mean):.2f} units worse than control A.
                        Consider stopping this treatment.
                        """)
                        
                elif context == "Before/After Analysis":
                    if contains_zero:
                        st.warning(f"""
                        **⚠️ No Clear Change Detected:**
                        The intervention may not have had a significant impact.
                        """)
                    elif diff_mean > 0:
                        st.success(f"""
                        **✅ Positive Change Detected:**
                        Performance improved by {diff_mean:.2f} units after intervention.
                        """)
        
        elif ci_type == "Difference in Proportions (Comparative rates)":
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**📊 Sample Data:**")
                
                st.markdown("**Group A (Control/Baseline):**")
                success_a = st.number_input("Successes A:", value=45, min_value=0, step=1, key="success_a")
                total_a = st.number_input("Total A:", value=200, min_value=1, step=1, key="total_a")
                
                st.markdown("**Group B (Treatment/Comparison):**")
                success_b = st.number_input("Successes B:", value=55, min_value=0, step=1, key="success_b")
                total_b = st.number_input("Total B:", value=180, min_value=1, step=1, key="total_b")
                
                confidence_level = st.slider("Confidence level:", 0.90, 0.99, 0.95, 0.01, key="diff_prop_conf")
                
                st.markdown("**💼 Business Context:**")
                context = st.selectbox(
                    "Type of comparison:",
                    ["Conversion Rate A/B Test", "Market Share Comparison", "Quality Rate Comparison", "Success Rate Analysis"],
                    key="diff_prop_context"
                )
            
            # Calculate proportions
            prop_a = success_a / total_a
            prop_b = success_b / total_b
            diff_prop = prop_b - prop_a
            
            # Calculate standard error for difference in proportions
            se_diff = np.sqrt((prop_a * (1 - prop_a) / total_a) + (prop_b * (1 - prop_b) / total_b))
            
            # Use z-distribution for large samples
            z_critical = stats.norm.ppf((1 + confidence_level) / 2)
            margin_error = z_critical * se_diff
            
            lower_bound = diff_prop - margin_error
            upper_bound = diff_prop + margin_error
            
            with col2:
                st.markdown("**📈 Results:**")
                st.metric("Proportion A", f"{prop_a:.1%}")
                st.metric("Proportion B", f"{prop_b:.1%}")
                st.metric("Difference (B - A)", f"{diff_prop:.1%}")
                st.metric(f"{confidence_level:.0%} Confidence Interval", 
                         f"[{lower_bound:.1%}, {upper_bound:.1%}]")
                st.metric("Margin of Error", f"± {margin_error:.1%}")
                
                # Business interpretation
                contains_zero = lower_bound <= 0 <= upper_bound
                
                if context == "Conversion Rate A/B Test":
                    if contains_zero:
                        st.warning(f"""
                        **⚠️ Inconclusive A/B Test:**
                        No significant difference detected between variants.
                        Current result: {diff_prop:.1%} difference
                        
                        **Recommendation:** 
                        - Increase sample size for more power
                        - Consider testing larger changes
                        """)
                    elif diff_prop > 0:
                        # Calculate business impact
                        daily_visitors = st.number_input("Daily visitors:", value=10000, step=1000)
                        revenue_per_conversion = st.number_input("Revenue per conversion ($):", value=50.0, step=5.0)
                        
                        daily_lift_low = daily_visitors * lower_bound * revenue_per_conversion
                        daily_lift_high = daily_visitors * upper_bound * revenue_per_conversion
                        annual_lift_low = daily_lift_low * 365
                        annual_lift_high = daily_lift_high * 365
                        
                        st.success(f"""
                        **✅ Significant Improvement Detected:**
                        Variant B converts {diff_prop:.1%} better than A.
                        
                        **💰 Revenue Impact (per day):**
                        - Conservative: ${daily_lift_low:,.0f}
                        - Optimistic: ${daily_lift_high:,.0f}
                        
                        **📈 Annual Revenue Impact:**
                        - Range: ${annual_lift_low:,.0f} - ${annual_lift_high:,.0f}
                        """)
                    else:
                        st.error(f"""
                        **❌ Variant B Underperforms:**
                        B converts {abs(diff_prop):.1%} worse than A.
                        Consider stopping this variant.
                        """)
        
        # Bootstrap Confidence Intervals
        with st.expander("🔄 Advanced: Bootstrap Confidence Intervals"):
            st.markdown("""
            ### The Modern Approach: Bootstrap Resampling
            
            When theoretical distributions don't apply (skewed data, complex statistics), 
            bootstrap provides a computational alternative:
            
            1. **Resample:** Draw samples from your sample (with replacement)
            2. **Calculate:** Compute statistic for each resample
            3. **Distribution:** Use percentiles of bootstrap distribution as CI
            
            **Advantages:**
            - Works for any statistic (median, correlation, ratios)
            - No distribution assumptions needed
            - Captures actual data characteristics
            
            **Business Applications:**
            - Customer lifetime value (highly skewed)
            - Ratio metrics (revenue per user)
            - Correlation between marketing spend and sales
            """)
            
            # Bootstrap demonstration
            st.markdown("**🎲 Bootstrap Demonstration**")
            
            # Generate sample data
            np.random.seed(42)
            sample_data = np.random.lognormal(5, 1, 100)  # Skewed data
            
            n_bootstrap = st.slider("Number of bootstrap samples:", 1000, 10000, 5000, 1000)
            confidence_level = st.slider("Confidence level:", 0.90, 0.99, 0.95, 0.01, key="bootstrap_conf")
            
            # Perform bootstrap
            bootstrap_means = []
            for _ in range(n_bootstrap):
                resample = np.random.choice(sample_data, size=len(sample_data), replace=True)
                bootstrap_means.append(np.mean(resample))
            
            # Calculate bootstrap CI
            lower_percentile = (1 - confidence_level) / 2
            upper_percentile = 1 - lower_percentile
            
            boot_lower = np.percentile(bootstrap_means, lower_percentile * 100)
            boot_upper = np.percentile(bootstrap_means, upper_percentile * 100)
            
            # Theoretical CI for comparison
            theory_mean = np.mean(sample_data)
            theory_se = np.std(sample_data, ddof=1) / np.sqrt(len(sample_data))
            z_critical = stats.norm.ppf((1 + confidence_level) / 2)
            theory_margin = z_critical * theory_se
            theory_lower = theory_mean - theory_margin
            theory_upper = theory_mean + theory_margin
            
            col5, col6 = st.columns(2)
            
            with col5:
                st.metric("Bootstrap CI", f"[{boot_lower:.2f}, {boot_upper:.2f}]")
                st.metric("Bootstrap Width", f"{boot_upper - boot_lower:.2f}")
            
            with col6:
                st.metric("Theoretical CI", f"[{theory_lower:.2f}, {theory_upper:.2f}]")
                st.metric("Theoretical Width", f"{theory_upper - theory_lower:.2f}")
            
            # Visualization
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=bootstrap_means, nbinsx=50, 
                                      name="Bootstrap Distribution",
                                      marker_color='#4a90e2'))
            fig.add_vline(x=boot_lower, line_dash="dash", line_color="green", 
                         annotation_text="Bootstrap Lower")
            fig.add_vline(x=boot_upper, line_dash="dash", line_color="green", 
                         annotation_text="Bootstrap Upper")
            fig.add_vline(x=theory_lower, line_dash="dot", line_color="red", 
                         annotation_text="Theory Lower")
            fig.add_vline(x=theory_upper, line_dash="dot", line_color="red", 
                         annotation_text="Theory Upper")
            
            fig.update_layout(
                title="Bootstrap vs Theoretical Confidence Intervals",
                xaxis_title="Sample Mean",
                yaxis_title="Frequency",
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
            
            st.info("""
            **🎯 Key Insight:** For skewed data, bootstrap CIs are often more accurate 
            than theoretical CIs because they don't assume normality.
            """)

    with tabs[2]:
        st.markdown("#### 🧪 Hypothesis Testing: Scientific Decision Making")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">The Gold Standard of Business Experiments</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                Every A/B test, every quality check, every performance comparison - they all use hypothesis testing. 
                It's the scientific method applied to business: make a claim, gather evidence, and decide if the 
                evidence is strong enough to reject the status quo. Companies like Amazon run thousands of these 
                tests daily, each one potentially worth millions.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # The Framework
        st.markdown("""
        ### 🎯 The Hypothesis Testing Framework
        
        **1. State Hypotheses:**
        - **Null (H₀):** The boring hypothesis - nothing interesting is happening
        - **Alternative (H₁):** Your exciting claim - there's a real effect
        
        **2. Set Decision Criteria:**
        - **Significance Level (α):** Risk of false positive (typically 5%)
        - **Test Statistic:** How we measure evidence against H₀
        
        **3. Collect Data & Calculate:**
        - Gather sample data
        - Calculate test statistic
        - Find p-value
        
        **4. Make Decision:**
        - p < α: Reject H₀ (evidence for effect)
        - p ≥ α: Fail to reject H₀ (insufficient evidence)
        
        **⚠️ Critical Distinction:** "Fail to reject" ≠ "Accept H₀". 
        We never prove H₀ true, we just lack evidence against it.
        """)
        
        # One-tailed vs Two-tailed Tests - Critical Decision Framework
        st.markdown("### 🎯 One-Tailed vs Two-Tailed Tests: When to Use What?")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255,193,7,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #ffc107;">
            <h4 style="color: #e65100; margin-bottom: 1rem;">⚠️ This Choice Affects Your Entire Test!</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 0;">
                Choosing between one-tailed and two-tailed tests is <strong>not just statistical</strong> - it's a 
                <strong>business strategy decision</strong> that affects your power, significance, and interpretation.
                You must decide <em>before</em> collecting data, based on your research question and business context.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Create comparison columns
        tail_col1, tail_col2 = st.columns(2)
        
        with tail_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4a90e2;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">🎯 One-Tailed Test (Directional)</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>When to Use:</strong> You have a specific directional prediction based on theory or prior evidence.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                    <strong>Business Scenarios:</strong><br>
                    • New checkout design should <em>improve</em> conversion<br>
                    • Drug treatment should <em>reduce</em> symptoms<br>
                    • Training program should <em>increase</em> performance<br>
                    • Cost optimization should <em>lower</em> expenses
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                    <strong>Hypothesis Example:</strong><br>
                    H₀: μ_new ≤ μ_old (no improvement)<br>
                    H₁: μ_new > μ_old (improvement)
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                    <strong>⚡ Advantage:</strong> More statistical power - easier to detect effects in your predicted direction
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">✅ When One-Tailed is Right</h4>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>1. Strong Theory:</strong> Extensive research suggests direction<br>
                    <strong>2. Business Logic:</strong> Change designed for specific improvement<br>
                    <strong>3. Resource Constraints:</strong> Need maximum power to detect effects<br>
                    <strong>4. Regulatory Context:</strong> Only care about improvement, not harm
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; color: #2e7d32;">
                    <strong>Example:</strong> Testing if new algorithm reduces fraud. You only care if it's better - 
                    worse performance isn't actionable insight.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with tail_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #2a5298;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">🔄 Two-Tailed Test (Non-directional)</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>When to Use:</strong> You want to detect any difference, regardless of direction.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                    <strong>Business Scenarios:</strong><br>
                    • Comparing two marketing strategies<br>
                    • Testing for any side effects of changes<br>
                    • Exploring unknown relationships<br>
                    • Academic research without predictions
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                    <strong>Hypothesis Example:</strong><br>
                    H₀: μ_A = μ_B (no difference)<br>
                    H₁: μ_A ≠ μ_B (any difference)
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                    <strong>🛡️ Advantage:</strong> More conservative - protects against unexpected effects in either direction
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #87ceeb;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">✅ When Two-Tailed is Right</h4>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>1. Exploratory Research:</strong> Genuine uncertainty about direction<br>
                    <strong>2. Safety Concerns:</strong> Need to detect harmful effects too<br>
                    <strong>3. Scientific Rigor:</strong> Academic standards often require it<br>
                    <strong>4. Regulatory Requirements:</strong> Must test for all effects
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; color: #2e7d32;">
                    <strong>Example:</strong> Testing new medication. Must detect both beneficial effects 
                    and harmful side effects.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Critical differences section
        st.markdown("""
        ### 🔢 The Mathematical Impact of Your Choice
        """)
        
        impact_col1, impact_col2, impact_col3 = st.columns(3)
        
        with impact_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(255,87,34,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                        border-radius: 10px; padding: 1.2rem; border-left: 3px solid #ff5722;">
                <h5 style="color: #d84315; margin-bottom: 0.8rem;">🎯 Critical Values</h5>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>One-tailed (α=0.05):</strong><br>
                    Critical value = 1.645
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                    <strong>Two-tailed (α=0.05):</strong><br>
                    Critical values = ±1.96
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with impact_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(156,39,176,0.1) 0%, rgba(233,30,99,0.05) 100%); 
                        border-radius: 10px; padding: 1.2rem; border-left: 3px solid #9c27b0;">
                <h5 style="color: #7b1fa2; margin-bottom: 0.8rem;">⚡ Statistical Power</h5>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>One-tailed:</strong><br>
                    Higher power in predicted direction
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                    <strong>Two-tailed:</strong><br>
                    Lower power, but detects effects either way
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with impact_col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(76,175,80,0.1) 0%, rgba(139,195,74,0.05) 100%); 
                        border-radius: 10px; padding: 1.2rem; border-left: 3px solid #4caf50;">
                <h5 style="color: #2e7d32; margin-bottom: 0.8rem;">📊 P-value Interpretation</h5>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>One-tailed:</strong><br>
                    P-value considers only one direction
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                    <strong>Two-tailed:</strong><br>
                    P-value considers both directions
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Decision framework
        st.markdown("""
        ### 🤔 Decision Framework: Ask Yourself These Questions
        
        **Before** looking at your data, answer these questions:
        
        1. **🎯 Do you have a specific directional prediction?**
           - Yes → Consider one-tailed
           - No → Use two-tailed
        
        2. **💼 What's your business context?**
           - Only care about improvement → One-tailed
           - Must detect any change → Two-tailed
        
        3. **🔬 What are the consequences of missing an effect?**
           - Missing improvement is costly → One-tailed (more power)
           - Missing any effect is dangerous → Two-tailed (more coverage)
        
        4. **📋 What do regulations/standards require?**
           - Scientific publication → Usually two-tailed
           - Internal business decision → Either could be appropriate
        
        **⚠️ Remember:** This decision must be made before seeing your data, based on your research question and business needs!
        """)
        
        # Interactive A/B Testing Simulator
        st.markdown("### 🚀 A/B Testing Command Center: E-commerce Checkout Optimization")
        
        # Detailed scenario explanation
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #4a90e2;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">🎯 The Business Problem</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 0.8rem;">
                <strong>Your e-commerce company</strong> is losing customers at checkout. The current checkout process has a 
                <strong>65% completion rate</strong> - meaning 35% of customers who start checkout abandon their carts.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 0.8rem;">
                <strong>Your team redesigned</strong> the checkout flow with fewer steps, clearer progress indicators, 
                and simplified payment options. Before rolling this out to all customers, you need to test if it actually works.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 0;">
                <strong>The question:</strong> Does the new checkout design significantly improve completion rates?
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # What we're testing - clear hypothesis
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                    border-radius: 12px; padding: 1.3rem; margin-bottom: 1.5rem; border-left: 4px solid #1e3c72;">
            <h4 style="color: #1e3c72; margin-bottom: 1rem;">📋 What We're Testing (Hypothesis)</h4>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.6rem;">
                <strong>Null Hypothesis (H₀):</strong> The new checkout design has the same completion rate as the current design<br>
                <em>H₀: p_new = p_current = 0.65 (65%)</em>
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.6rem;">
                <strong>Alternative Hypothesis (H₁):</strong> The new checkout design has a higher completion rate<br>
                <em>H₁: p_new > p_current (one-tailed test)</em>
            </p>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                <strong>Why one-tailed?</strong> We specifically designed the new checkout to improve completion rates, 
                so we're only interested in testing if it's <em>better</em>, not just different.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # The experiment setup
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                    border-radius: 12px; padding: 1.3rem; margin-bottom: 1.5rem; border-left: 4px solid #2a5298;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">🧪 The Experiment Setup</h4>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.6rem;">
                <strong>Control Group:</strong> Customers who see the current checkout design<br>
                <strong>Treatment Group:</strong> Customers who see the new checkout design
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.6rem;">
                <strong>Random Assignment:</strong> Each visitor is randomly assigned to either control or treatment<br>
                <strong>Success Metric:</strong> Checkout completion (binary: completed = 1, abandoned = 0)
            </p>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                <strong>Default Test:</strong> 5,000 visitors each group, with treatment showing ~69% completion rate
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # What the calculator will do
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                    border-radius: 12px; padding: 1.3rem; margin-bottom: 1.5rem; border-left: 4px solid #87ceeb;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">🔢 What the Statistical Test Will Tell Us</h4>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.6rem;">
                <strong>Z-Statistic:</strong> How many standard errors away from zero our observed difference is<br>
                <strong>P-Value:</strong> The probability of seeing this difference (or larger) if there's actually no improvement<br>
                <strong>Effect Size:</strong> How big the practical difference is (Cohen's h for proportions)
            </p>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                <strong>Business Decision:</strong> If p-value < α (significance level), we conclude the new design is better
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Justify why this is one-tailed
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(76,175,80,0.1) 0%, rgba(139,195,74,0.05) 100%); 
                    border-radius: 12px; padding: 1.2rem; margin-bottom: 1.5rem; border-left: 4px solid #4caf50;">
            <h4 style="color: #2e7d32; margin-bottom: 1rem;">✅ Why This Example Uses a One-Tailed Test</h4>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.6rem;">
                <strong>Clear Business Direction:</strong> We specifically redesigned the checkout to improve completion rates. 
                We're not just looking for "any difference" - we want to know if it's <em>better</em>.
            </p>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                <strong>Strategic Advantage:</strong> One-tailed test gives us more statistical power to detect the improvement 
                we're specifically testing for. With the same data, we're more likely to detect a real improvement.
            </p>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                <strong>Business Logic:</strong> If the new design performs worse, that's still actionable information - 
                we don't implement it. We don't need statistical significance to make that obvious decision.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
                st.markdown("**🎛️ Test Parameters:**")
                
                # Control group (current checkout)
                control_visitors = st.number_input("Control group visitors:", 
                                                  min_value=100, max_value=100000, 
                                                  value=5000, step=100)
                control_conversions = st.number_input("Control conversions:", 
                                                     min_value=0, max_value=control_visitors,
                                                     value=3250, step=10)
                
                # Treatment group (new checkout)
                treatment_visitors = st.number_input("Treatment group visitors:", 
                                                    min_value=100, max_value=100000,
                                                    value=5000, step=100)
                treatment_conversions = st.number_input("Treatment conversions:", 
                                                       min_value=0, max_value=treatment_visitors,
                                                       value=3450, step=10)
                
                significance_level = st.selectbox("Significance level (α):", 
                                                [0.01, 0.05, 0.10], index=1)
                
                # Fixed to one-tailed test - business logic dictates this
                st.markdown("**🎯 Test Type: One-Tailed (Directional)**")
                st.info("""
                **Why One-Tailed?** We specifically designed the new checkout to improve completion rates. 
                We're only interested in testing if it's better, not just different. This gives us more 
                statistical power to detect the improvement we're looking for.
                """)
                test_type = "One-tailed (better)"  # Fixed choice
        
        # Calculate test statistics
        control_rate = control_conversions / control_visitors
        treatment_rate = treatment_conversions / treatment_visitors
        
        # Pooled proportion for standard error
        pooled_prop = (control_conversions + treatment_conversions) / (control_visitors + treatment_visitors)
        se = np.sqrt(pooled_prop * (1 - pooled_prop) * (1/control_visitors + 1/treatment_visitors))
        
        # Z-statistic
        z_stat = (treatment_rate - control_rate) / se
        
        # P-value (one-tailed test)
        p_value = 1 - stats.norm.cdf(z_stat)
        
        # Effect size (Cohen's h for proportions)
        cohens_h = 2 * (np.arcsin(np.sqrt(treatment_rate)) - np.arcsin(np.sqrt(control_rate)))
        
        # Confidence interval for difference (one-tailed)
        z_critical = stats.norm.ppf(1 - significance_level)
        ci_margin = z_critical * se
        diff_lower = (treatment_rate - control_rate) - ci_margin
        diff_upper = (treatment_rate - control_rate) + ci_margin
        
        with col2:
                st.markdown("**📊 Test Results:**")
                
                col2a, col2b = st.columns(2)
                
                with col2a:
                    st.metric("Control Rate", f"{control_rate:.2%}")
                    st.metric("Treatment Rate", f"{treatment_rate:.2%}")
                
                with col2b:
                    st.metric("Absolute Lift", f"{(treatment_rate - control_rate):.2%}")
                    st.metric("Relative Lift", f"{((treatment_rate - control_rate)/control_rate):.1%}")
                
                st.metric("Z-Statistic", f"{z_stat:.3f}")
                st.metric("P-Value", f"{p_value:.4f}")
                st.metric("Effect Size (Cohen's h)", f"{cohens_h:.3f}")
                
                # Decision
                if p_value < significance_level:
                    st.success(f"""
                    ✅ **Statistically Significant!** (p = {p_value:.4f} < {significance_level})
                    
                    The new checkout design shows a significant improvement.
                    Confidence interval for lift: [{diff_lower:.2%}, {diff_upper:.2%}]
                    """)
                    
                    # Business impact calculation
                    monthly_visitors = st.number_input("Monthly checkout visitors:", 
                                                      value=100000, step=10000)
                    avg_order_value = st.number_input("Average order value ($):", 
                                                     value=75.0, step=5.0)
                    
                    current_monthly_revenue = monthly_visitors * control_rate * avg_order_value
                    new_monthly_revenue = monthly_visitors * treatment_rate * avg_order_value
                    monthly_lift_revenue = new_monthly_revenue - current_monthly_revenue
                    
                    st.info(f"""
                    **💰 Business Impact:**
                    - Current monthly revenue: ${current_monthly_revenue:,.0f}
                    - Projected monthly revenue: ${new_monthly_revenue:,.0f}
                    - Monthly revenue increase: ${monthly_lift_revenue:,.0f}
                    - Annual revenue increase: ${monthly_lift_revenue * 12:,.0f}
                    
                    **🎯 Recommendation:** Implement the new checkout design immediately.
                    """)
                else:
                    st.warning(f"""
                    ❓ **Not Statistically Significant** (p = {p_value:.4f} ≥ {significance_level})
                    
                    Insufficient evidence to conclude the new design is better.
                    Consider running the test longer or with more traffic.
                    """)
                    
                    # Sample size calculator for desired power
                    desired_power = 0.80
                    effect_to_detect = 0.02  # 2% absolute improvement
                    
                    z_alpha = stats.norm.ppf(1 - significance_level)
                    z_beta = stats.norm.ppf(desired_power)
                    
                    p1 = control_rate
                    p2 = p1 + effect_to_detect
                    p_bar = (p1 + p2) / 2
                    
                    n_required = ((z_alpha + z_beta) ** 2 * (p1*(1-p1) + p2*(1-p2))) / (effect_to_detect ** 2)
                    n_required = int(np.ceil(n_required))
                    
                    st.info(f"""
                    **📈 Sample Size Recommendation:**
                    To detect a {effect_to_detect:.1%} improvement with {desired_power:.0%} power:
                    - Required sample size per group: {n_required:,}
                    - Current sample size: {control_visitors:,}
                    - Additional samples needed: {max(0, n_required - control_visitors):,}
                    """)
        
        # Visualization of hypothesis test
        st.markdown("### 📊 Hypothesis Test Visualization")
        
        # Create null distribution
        x_range = np.linspace(-4, 4, 1000)
        y_null = stats.norm.pdf(x_range, 0, 1)
        
        fig = go.Figure()
        
        # Add null distribution
        fig.add_trace(go.Scatter(x=x_range, y=y_null, mode='lines',
                                name='Null Distribution (H₀)',
                                line=dict(color='#4a90e2', width=2)))
        
        # Shade rejection region (one-tailed test - right side only)
        x_reject = x_range[x_range > z_critical]
        y_reject = stats.norm.pdf(x_reject, 0, 1)
        fig.add_trace(go.Scatter(x=x_reject, y=y_reject, 
                                fill='tozeroy', mode='lines',
                                name='Rejection Region',
                                        line=dict(color='red', width=0),
                                        fillcolor='rgba(255,0,0,0.2)'))
        
        # Add observed test statistic
        fig.add_vline(x=z_stat, line_dash="dash", line_color="green", line_width=3,
                     annotation_text=f"Observed Z = {z_stat:.3f}")
        
        # Add critical value (one-tailed test)
        fig.add_vline(x=z_critical, line_dash="dot", line_color="red",
                     annotation_text=f"Critical = {z_critical:.3f}")
        
        fig.update_layout(
            title=f"Hypothesis Test: One-Tailed (α = {significance_level})",
            xaxis_title="Z-Score",
            yaxis_title="Probability Density",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # P-value interpretation guide
        st.markdown("""
        ### 🎓 Understanding P-Values
        
        **What p-value really means:**
        The probability of seeing results at least as extreme as yours, assuming H₀ is true.
        
        **What p-value does NOT mean:**
        - ❌ The probability that H₀ is true
        - ❌ The probability that H₁ is false
        - ❌ The probability that results are due to chance
        
        **P-value Interpretation Scale:**
        - p < 0.001: Very strong evidence against H₀
        - p < 0.01: Strong evidence against H₀
        - p < 0.05: Moderate evidence against H₀
        - p < 0.10: Weak evidence against H₀
        - p ≥ 0.10: Little to no evidence against H₀
        
        **⚠️ The Replication Crisis:** 
        Many published findings fail to replicate. Why?
        - P-hacking: Testing until p < 0.05
        - Multiple testing without correction
        - Publication bias: Only significant results published
        - Small sample sizes with low power
        
        **Best Practices:**
        1. Pre-register hypotheses before looking at data
        2. Use Bonferroni correction for multiple tests
        3. Report effect sizes, not just p-values
        4. Consider practical significance, not just statistical
        """)
        
        # Error Types Deep Dive
        with st.expander("⚠️ Type I and Type II Errors Explained"):
            st.markdown("""
            ### The Two Ways to Be Wrong
            """)
            
            error_df = pd.DataFrame({
                'Decision': ['Reject H₀', 'Fail to Reject H₀'],
                'H₀ True (No Effect)': ['Type I Error (α)\nFalse Positive\n"Fire alarm when no fire"', 
                                       'Correct Decision (1-α)\nTrue Negative'],
                'H₁ True (Effect Exists)': ['Correct Decision (Power)\nTrue Positive', 
                                           'Type II Error (β)\nFalse Negative\n"No alarm when fire exists"']
            })
            
            st.dataframe(error_df.set_index('Decision'), use_container_width=True)
            
            st.markdown("""
            **Business Examples:**
            
            **Type I Error (False Positive):**
            - Implementing a worse checkout design thinking it's better
            - Launching a product feature that doesn't actually help
            - Cost: Wasted resources, opportunity cost
            
            **Type II Error (False Negative):**
            - Not implementing a better checkout design
            - Missing a profitable opportunity
            - Cost: Lost revenue, competitive disadvantage
            
            **The Trade-off:**
            - Decreasing α increases β (and vice versa)
            - Only way to reduce both: Increase sample size
            - Business decision: Which error is more costly?
            
            **Industry Standards:**
            - Medical trials: α = 0.05, Power = 0.80
            - Tech A/B tests: α = 0.05, Power = 0.80
            - Manufacturing QC: α = 0.01, Power = 0.95
            """)

    with tabs[3]:
        st.markdown("#### 🔬 Statistical Tests: The Complete Business Guide")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">Your Statistical Test Toolbox</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                Statistical tests are like diagnostic tools - each designed for specific business questions and data types. 
                Understanding when and why to use each test is crucial for making sound business decisions. 
                This comprehensive guide covers the essential tests every business analyst should understand.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Fundamental Concepts First
        st.markdown("### 🧠 Essential Concepts You Need to Understand")
        
        concept_col1, concept_col2 = st.columns(2)
        
        with concept_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">🎯 What is "Independence"?</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>Independence</strong> means that knowing the value of one variable gives you no information about another variable.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                    <strong>Business Examples:</strong><br>
                    • Independent: Customer age and product preference<br>
                    • NOT Independent: Marketing spend and sales revenue<br>
                    • Independent: Employee department and coffee preference<br>
                    • NOT Independent: Education level and salary
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                    <strong>Why it matters:</strong> Independence assumptions determine which statistical tests are valid.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with concept_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #2a5298;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">📊 Parametric vs Non-Parametric Tests</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>Parametric:</strong> Assume data follows a specific distribution (usually normal)
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                    <strong>Non-Parametric:</strong> Make no assumptions about data distribution - work with any data shape<br>
                    Also called "distribution-free" tests
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                    <strong>When to use Non-Parametric:</strong> Small samples, skewed data, ordinal data, or when normality assumptions fail
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Test Categories Overview
        st.markdown("### 🗂️ Statistical Tests by Category")
        
        # Create main test categories
        test_col1, test_col2, test_col3 = st.columns(3)
        
        with test_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4a90e2;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">📏 Comparing Means</h4>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Compare average values between groups
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                    • One-sample t-test<br>
                    • Two-sample t-test<br>
                    • Paired t-test<br>
                    • One-way ANOVA<br>
                    • Mann-Whitney U<br>
                    • Wilcoxon Signed-Rank
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with test_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #87ceeb;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">🔗 Testing Relationships</h4>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> See if variables are related or independent
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                    • Chi-square Independence<br>
                    • Chi-square Goodness-of-Fit<br>
                    • Correlation tests<br>
                    • Fisher's Exact Test
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with test_col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">📊 Testing Proportions</h4>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Compare rates, percentages, or success rates
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0;">
                    • One-proportion test<br>
                    • Two-proportion test<br>
                    • McNemar's test<br>
                    • Binomial test
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Detailed Test Explanations
        st.markdown("### 📚 Detailed Guide to Essential Statistical Tests")
        
        st.markdown("""
        Each statistical test is designed for specific business scenarios. Here's when and why to use 
        the most important tests in business analytics:
        """)
        
        # T-Tests Family
        st.markdown("""
        #### 1️⃣ The T-Test Family: Comparing Means
        """)
        
        t_test_col1, t_test_col2 = st.columns(2)
        
        with t_test_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4a90e2;">
                <h5 style="color: #2a5298; margin-bottom: 0.8rem;">🎯 One-Sample T-Test</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Compare your sample mean to a known target value
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>When to Use:</strong><br>
                    • Testing if average customer satisfaction meets target (e.g., 8.0/10)<br>
                    • Checking if production time meets standard (e.g., 120 seconds)<br>
                    • Validating if website load time meets SLA (e.g., < 3 seconds)
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>Requirements:</strong> Sample should be roughly normal, independent observations
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #1e3c72;">
                <h5 style="color: #1e3c72; margin-bottom: 0.8rem;">👫 Paired T-Test</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Compare two measurements from the same subjects
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>When to Use:</strong><br>
                    • Before/after training performance scores<br>
                    • Pre/post marketing campaign sales<br>
                    • Same customers' satisfaction before/after service change<br>
                    • Blood pressure before/after medication
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>Key Point:</strong> Paired reduces variability - more powerful than independent samples
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with t_test_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #2a5298;">
                <h5 style="color: #2a5298; margin-bottom: 0.8rem;">⚖️ Two-Sample T-Test</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Compare means between two independent groups
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>When to Use:</strong><br>
                    • Male vs Female average purchase amount<br>
                    • iOS vs Android app engagement time<br>
                    • Treatment A vs Treatment B effectiveness<br>
                    • New hires vs experienced employees performance
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>Assumptions:</strong> Both groups roughly normal, independent, similar variances
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #87ceeb;">
                <h5 style="color: #2a5298; margin-bottom: 0.8rem;">📊 One-Way ANOVA</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Compare means across three or more groups
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>When to Use:</strong><br>
                    • Compare sales across North, South, East, West regions<br>
                    • Test three different website designs<br>
                    • Compare satisfaction across multiple departments<br>
                    • Analyze performance across different age groups
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>Follow-up:</strong> If significant, use post-hoc tests to see which groups differ
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Chi-Square Tests
        st.markdown("""
        #### 2️⃣ Chi-Square Tests: Testing Relationships in Categorical Data
        """)
        
        chi_col1, chi_col2 = st.columns(2)
        
        with chi_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(255,87,34,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #ff5722;">
                <h5 style="color: #d84315; margin-bottom: 0.8rem;">🔗 Chi-Square Test of Independence</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Test if two categorical variables are independent
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>Business Questions:</strong><br>
                    • Is customer age group related to product choice?<br>
                    • Are marketing channel and conversion rate independent?<br>
                    • Is employee department related to job satisfaction?<br>
                    • Does gender affect brand preference?
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>How it works:</strong> Compares observed frequencies to what we'd expect if variables were unrelated
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with chi_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(156,39,176,0.1) 0%, rgba(233,30,99,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #9c27b0;">
                <h5 style="color: #7b1fa2; margin-bottom: 0.8rem;">📋 Chi-Square Goodness-of-Fit</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Test if sample matches expected distribution
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>Business Applications:</strong><br>
                    • Do customer visits follow expected daily pattern?<br>
                    • Is demand evenly distributed across regions?<br>
                    • Do defects occur randomly or in patterns?<br>
                    • Are survey responses uniformly distributed?
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>Example:</strong> Testing if 25% of customers prefer each of 4 product variants
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Non-Parametric Tests
        st.markdown("""
        #### 3️⃣ Non-Parametric Tests: When Data Doesn't Follow Normal Distribution
        """)
        
        nonparam_col1, nonparam_col2 = st.columns(2)
        
        with nonparam_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(76,175,80,0.1) 0%, rgba(139,195,74,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4caf50;">
                <h5 style="color: #2e7d32; margin-bottom: 0.8rem;">🎯 Mann-Whitney U Test</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Non-parametric alternative to two-sample t-test
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>When to Use:</strong><br>
                    • Skewed data (income, response times)<br>
                    • Ordinal data (satisfaction ratings 1-5)<br>
                    • Small sample sizes<br>
                    • When normality assumptions fail
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>How it works:</strong> Ranks all values and compares rank sums between groups
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with nonparam_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(3,169,244,0.1) 0%, rgba(33,150,243,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #03a9f4;">
                <h5 style="color: #0277bd; margin-bottom: 0.8rem;">🔄 Wilcoxon Signed-Rank Test</h5>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.6rem;">
                    <strong>Purpose:</strong> Non-parametric alternative to paired t-test
                </p>
                <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0.6rem;">
                    <strong>When to Use:</strong><br>
                    • Before/after data that's not normally distributed<br>
                    • Ordinal paired data<br>
                    • Small paired samples<br>
                    • Presence of outliers in paired data
                </p>
                <p style="font-size: 0.75rem; line-height: 1.2; margin-bottom: 0; font-style: italic;">
                    <strong>Advantage:</strong> More robust to outliers than paired t-test
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Quick Decision Matrix
        st.markdown("""
        #### 🎯 Quick Test Selection Decision Matrix
        
        Use this flowchart to quickly choose the right test for your business question:
        """)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255,193,7,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #ffc107;">
            <h4 style="color: #e65100; margin-bottom: 1rem;">📋 Step-by-Step Decision Process</h4>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                <strong>1. What type of data do you have?</strong><br>
                • Continuous (measurements, counts) → Consider t-tests, ANOVA<br>
                • Categorical (categories, yes/no) → Consider Chi-square tests<br>
                • Ordinal (rankings, Likert scales) → Consider non-parametric tests
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                <strong>2. How many groups are you comparing?</strong><br>
                • One group vs standard → One-sample t-test<br>
                • Two groups → Two-sample t-test or Mann-Whitney U<br>
                • Three+ groups → ANOVA or Kruskal-Wallis
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                <strong>3. Are your groups related?</strong><br>
                • Independent groups → Two-sample t-test<br>
                • Paired/matched → Paired t-test or Wilcoxon signed-rank
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                <strong>4. Does your data meet assumptions?</strong><br>
                • Normal distribution, adequate sample size → Parametric tests<br>
                • Skewed, small samples, ordinal data → Non-parametric tests
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Summary and Bridge to Advanced Topics
        st.markdown("""
        ### 🎓 Key Takeaways for Business Analysts
        
        **Remember these principles:**
        
        1. **🎯 Match the test to your question** - Each test answers a specific type of business question
        2. **📊 Check your assumptions** - Parametric tests are powerful but require specific conditions
        3. **🔄 Non-parametric as backup** - When assumptions fail, non-parametric tests still work
        4. **🧪 Independence matters** - Make sure your samples are independent unless using paired tests
        5. **📈 Effect size matters too** - Statistical significance ≠ business significance
        
        **Next Steps:**
        - Learn about power analysis to plan adequate sample sizes
        - Understand effect sizes to interpret practical significance
        - Explore modern approaches like bootstrap methods and Bayesian statistics
        """)
        
        # Clean end to remove old content
        st.markdown("""
        ---
        
        **💡 Pro Tip:** The best statistical test is the one that correctly answers your business question 
        with data that meets the test's assumptions. When in doubt, consult with a statistician or start 
        with descriptive statistics to understand your data better.
        """)
        
        # OLD CONTENT COMMENTED OUT - REPLACED WITH COMPREHENSIVE EXPLANATIONS ABOVE
        """
        # This was the old interactive calculator section - now replaced with explanations above
        st.markdown("---")
        st.markdown("### 🧮 Interactive Statistical Test Calculator")
        
        test_choice = st.selectbox(
            "Select a test to perform:",
            ["Two-Sample t-test", "Paired t-test", "One-Way ANOVA", 
             "Chi-Square Independence", "Mann-Whitney U (Non-parametric)"]
        )
        
        # if test_choice == "Two-Sample t-test":
        #     st.markdown(\"\"\"
        #     #### 📊 Two-Sample t-test
        #     **Use Case:** Compare average customer satisfaction between two store locations
        #     \"\"\")
        #     
        #     col3, col4 = st.columns(2)
        
        #         if n_groups == "One group":
        #             st.success("**One-Sample t-test**")
        #             st.info("Compare a sample mean to a known value")
        #         elif n_groups == "Two groups":
        #             if paired == "Independent groups":
        #                 st.success("**Two-Sample t-test**")
        #                 st.info("Compare means of two independent groups")
        #             else:
        #                 st.success("**Paired t-test**")
        #                 st.info("Compare means of matched pairs")
        #         else:
        #             st.success("**One-Way ANOVA**")
        #             st.info("Compare means across multiple groups")
        #     else:
        #         if test_goal == "Goodness of fit":
        #             st.success("**Chi-Square Goodness of Fit**")
        #             st.info("Test if data follows expected distribution")
        #         elif test_goal == "Independence":
        #             st.success("**Chi-Square Test of Independence**")
        #             st.info("Test if two categorical variables are related")
        #         else:
        #             st.success("**Chi-Square Test of Homogeneity**")
        #             st.info("Test if distributions are same across groups")
        # 
        # # Interactive Test Implementation
        # st.markdown("---")
        # st.markdown("### 🧮 Interactive Statistical Test Calculator")
        # 
        # test_choice = st.selectbox(
        #     "Select a test to perform:",
        #     ["Two-Sample t-test", "Paired t-test", "One-Way ANOVA", 
        #      "Chi-Square Independence", "Mann-Whitney U (Non-parametric)"]
        # )
        \"\"\"
        # END OF FIRST COMMENTED SECTION
        
        # START OF SECOND COMMENTED SECTION - MORE OLD CONTENT TO REMOVE
        \"\"\"
        if test_choice == "Two-Sample t-test":
            st.markdown('''
            #### 📊 Two-Sample t-test
            **Use Case:** Compare average customer satisfaction between two store locations
            ''')
            
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("**Group A Data:**")
                group_a_input = st.text_area(
                    "Enter values (comma-separated):",
                    "78, 82, 85, 79, 81, 84, 80, 83, 77, 86",
                    key="group_a"
                )
                
                st.markdown("**Group B Data:**")
                group_b_input = st.text_area(
                    "Enter values (comma-separated):",
                    "72, 75, 71, 74, 73, 70, 76, 69, 77, 68",
                    key="group_b"
                )
                
                equal_var = st.checkbox("Assume equal variances?", value=True)
                alpha = st.selectbox("Significance level:", [0.05, 0.01, 0.10], key="alpha_t")
            
            try:
                group_a = np.array([float(x.strip()) for x in group_a_input.split(',')])
                group_b = np.array([float(x.strip()) for x in group_b_input.split(',')])
                
                # Perform t-test
                t_stat, p_value = stats.ttest_ind(group_a, group_b, equal_var=equal_var)
                
                # Calculate effect size (Cohen's d)
                pooled_std = np.sqrt(((len(group_a)-1)*np.var(group_a, ddof=1) + 
                                     (len(group_b)-1)*np.var(group_b, ddof=1)) / 
                                    (len(group_a) + len(group_b) - 2))
                cohens_d = (np.mean(group_a) - np.mean(group_b)) / pooled_std
                
                # Confidence interval for difference
                se_diff = pooled_std * np.sqrt(1/len(group_a) + 1/len(group_b))
                df = len(group_a) + len(group_b) - 2
                t_critical = stats.t.ppf(1 - alpha/2, df)
                ci_lower = (np.mean(group_a) - np.mean(group_b)) - t_critical * se_diff
                ci_upper = (np.mean(group_a) - np.mean(group_b)) + t_critical * se_diff
                
                with col4:
                    st.markdown("**📊 Results:**")
                    
                    col4a, col4b = st.columns(2)
                    with col4a:
                        st.metric("Group A Mean", f"{np.mean(group_a):.2f}")
                        st.metric("Group B Mean", f"{np.mean(group_b):.2f}")
                    
                    with col4b:
                        st.metric("Difference", f"{np.mean(group_a) - np.mean(group_b):.2f}")
                        st.metric("Effect Size (d)", f"{cohens_d:.3f}")
                    
                    st.metric("t-Statistic", f"{t_stat:.3f}")
                    st.metric("p-Value", f"{p_value:.4f}")
                    st.metric(f"{(1-alpha):.0%} CI for Difference", 
                             f"[{ci_lower:.2f}, {ci_upper:.2f}]")
                    
                    if p_value < alpha:
                        st.success(f'''
                        ✅ **Significant Difference** (p = {p_value:.4f} < {alpha})
                        
                        Group A performs significantly better than Group B.
                        ''')
                    else:
                        st.info(f'''
                        ❓ **No Significant Difference** (p = {p_value:.4f} ≥ {alpha})
                        
                        Insufficient evidence for a difference between groups.
                        ''')
                    
                    # Effect size interpretation
                    if abs(cohens_d) < 0.2:
                        effect_interp = "Negligible effect"
                    elif abs(cohens_d) < 0.5:
                        effect_interp = "Small effect"
                    elif abs(cohens_d) < 0.8:
                        effect_interp = "Medium effect"
                    else:
                        effect_interp = "Large effect"
                    
                    st.info(f"**Effect Size Interpretation:** {effect_interp}")
                
                # Visualization
                fig = go.Figure()
                fig.add_trace(go.Box(y=group_a, name="Group A", marker_color='#4a90e2'))
                fig.add_trace(go.Box(y=group_b, name="Group B", marker_color='#87ceeb'))
                fig.update_layout(
                    title="Group Comparison",
                    yaxis_title="Value",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error: {str(e)}. Please check your data input.")
        
        elif test_choice == "One-Way ANOVA":
            st.markdown('''
            #### 📊 One-Way ANOVA
            **Use Case:** Compare sales performance across multiple regions
            ''')
            
            col5, col6 = st.columns(2)
            
            with col5:
                st.markdown("**Enter data for each group:**")
                
                group1 = st.text_area("Group 1 (e.g., Region A):", 
                                     "120, 125, 118, 122, 119, 124, 121")
                group2 = st.text_area("Group 2 (e.g., Region B):", 
                                     "110, 115, 112, 108, 114, 111, 113")
                group3 = st.text_area("Group 3 (e.g., Region C):", 
                                     "130, 128, 132, 129, 131, 127, 133")
                
                alpha_anova = st.selectbox("Significance level:", [0.05, 0.01, 0.10], 
                                          key="alpha_anova")
            
            try:
                g1 = np.array([float(x.strip()) for x in group1.split(',')])
                g2 = np.array([float(x.strip()) for x in group2.split(',')])
                g3 = np.array([float(x.strip()) for x in group3.split(',')])
                
                # Perform ANOVA
                f_stat, p_value = stats.f_oneway(g1, g2, g3)
                
                # Calculate eta squared (effect size)
                all_data = np.concatenate([g1, g2, g3])
                grand_mean = np.mean(all_data)
                
                ss_between = (len(g1) * (np.mean(g1) - grand_mean)**2 + 
                             len(g2) * (np.mean(g2) - grand_mean)**2 + 
                             len(g3) * (np.mean(g3) - grand_mean)**2)
                
                ss_total = np.sum((all_data - grand_mean)**2)
                eta_squared = ss_between / ss_total
                
                with col6:
                    st.markdown("**📊 ANOVA Results:**")
                    
                    st.metric("F-Statistic", f"{f_stat:.3f}")
                    st.metric("p-Value", f"{p_value:.4f}")
                    st.metric("Effect Size (η²)", f"{eta_squared:.3f}")
                    
                    if p_value < alpha_anova:
                        st.success(f'''
                        ✅ **Significant Difference** (p = {p_value:.4f} < {alpha_anova})
                        
                        At least one group differs significantly from the others.
                        Post-hoc tests recommended to identify which groups differ.
                        ''')
                        
                        # Tukey HSD post-hoc test
                        from scipy.stats import tukey_hsd
                        
                        res = tukey_hsd(g1, g2, g3)
                        
                        st.markdown("**Post-hoc Analysis (Tukey HSD):**")
                        st.write(res)
                        
                    else:
                        st.info(f'''
                        ❓ **No Significant Difference** (p = {p_value:.4f} ≥ {alpha_anova})
                        
                        No evidence of differences between groups.
                        ''')
                    
                    # Effect size interpretation
                    if eta_squared < 0.01:
                        effect_interp = "Negligible effect"
                    elif eta_squared < 0.06:
                        effect_interp = "Small effect"
                    elif eta_squared < 0.14:
                        effect_interp = "Medium effect"
                    else:
                        effect_interp = "Large effect"
                    
                    st.info(f"**Effect Size Interpretation:** {effect_interp}")
                
                # Visualization
                fig = go.Figure()
                fig.add_trace(go.Box(y=g1, name="Group 1", marker_color='#4a90e2'))
                fig.add_trace(go.Box(y=g2, name="Group 2", marker_color='#87ceeb'))
                fig.add_trace(go.Box(y=g3, name="Group 3", marker_color='#2a5298'))
                
                # Add mean line
                fig.add_hline(y=grand_mean, line_dash="dash", line_color="red",
                            annotation_text=f"Grand Mean = {grand_mean:.2f}")
                
                fig.update_layout(
                    title="ANOVA: Group Comparisons",
                    yaxis_title="Value",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error: {str(e)}. Please check your data input.")
        """
        # END OF COMMENTED OUT OLD CONTENT

    with tabs[4]:
        st.markdown("#### ⚡ Advanced Topics: Power, Effect Size, and Modern Approaches")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">Beyond P-Values: The Complete Picture</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                P-values tell you if an effect exists, but not if it matters. Power analysis ensures your 
                tests can detect meaningful effects. Effect sizes quantify practical importance. Together, 
                they transform statistical analysis from academic exercise to business intelligence.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Power Analysis Deep Dive
        st.markdown("### 💪 Statistical Power: Designing Tests That Work")
        
        st.markdown("""
        **Power = Probability of detecting an effect when it truly exists**
        
        Four interconnected factors:
        1. **Sample Size (n):** More data = more power
        2. **Effect Size (d):** Larger effects = easier to detect
        3. **Significance Level (α):** Higher α = more power (but more false positives)
        4. **Power (1-β):** Industry standard = 80%
        
        **The Iron Law:** Fix any three, and the fourth is determined.
        """)
        
        # Interactive Power Calculator
        st.markdown("### 🧮 A/B Test Power Calculator")
        
        calc_type = st.selectbox(
            "What do you want to calculate?",
            ["Sample Size (most common)", "Power", "Minimum Detectable Effect"]
        )
        
        col1, col2 = st.columns(2)
        
        if calc_type == "Sample Size (most common)":
            with col1:
                st.markdown("**📊 Test Parameters:**")
                
                baseline_rate = st.slider("Baseline conversion rate:", 
                                         0.01, 0.30, 0.05, 0.01,
                                         format="%.1f%%")
                min_effect = st.slider("Minimum effect to detect (relative):", 
                                       0.05, 0.50, 0.20, 0.05,
                                       format="%.0f%%")
                desired_power = st.slider("Desired power:", 
                                         0.70, 0.95, 0.80, 0.05,
                                         format="%.0f%%")
                sig_level = st.selectbox("Significance level:", 
                                        [0.05, 0.01, 0.10], key="power_alpha")
                test_type = st.radio("Test type:", ["Two-sided", "One-sided"])
                
                # Business context
                st.markdown("**💼 Business Context:**")
                daily_traffic = st.number_input("Daily traffic per group:", 
                                               value=1000, step=100)
                cost_per_day = st.number_input("Cost per day of testing ($):", 
                                              value=100, step=10)
            
            # Calculate required sample size
            p1 = baseline_rate
            p2 = baseline_rate * (1 + min_effect)
            
            # Use normal approximation
            if test_type == "Two-sided":
                z_alpha = stats.norm.ppf(1 - sig_level/2)
            else:
                z_alpha = stats.norm.ppf(1 - sig_level)
            
            z_beta = stats.norm.ppf(desired_power)
            
            # Pooled variance for sample size calculation
            p_bar = (p1 + p2) / 2
            
            n = ((z_alpha * np.sqrt(2 * p_bar * (1 - p_bar)) + 
                  z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / ((p2 - p1) ** 2)
            
            n_per_group = int(np.ceil(n))
            total_sample = 2 * n_per_group
            
            # Time and cost calculations
            days_needed = np.ceil(n_per_group / daily_traffic)
            total_cost = days_needed * cost_per_day * 2  # Two groups
            
            with col2:
                st.markdown("**📈 Results:**")
                
                st.metric("Sample Size per Group", f"{n_per_group:,}")
                st.metric("Total Sample Size", f"{total_sample:,}")
                st.metric("Test Duration", f"{days_needed:.0f} days")
                st.metric("Total Cost", f"${total_cost:,.0f}")
                
                # Expected outcomes
                expected_control = n_per_group * p1
                expected_treatment = n_per_group * p2
                expected_lift = expected_treatment - expected_control
                
                st.info(f'''
                **📊 Expected Outcomes:**
                - Control conversions: ~{expected_control:.0f}
                - Treatment conversions: ~{expected_treatment:.0f}
                - Absolute lift: {p2 - p1:.2%}
                - Conversions gained: ~{expected_lift:.0f}
                
                **⚠️ Important:** This assumes:
                - No peeking (wait for full sample)
                - Stable conversion rates
                - No external factors
                ''')
        
        elif calc_type == "Power":
            with col1:
                st.markdown("**📊 Test Parameters:**")
                
                baseline_rate = st.slider("Baseline conversion rate:", 
                                         0.01, 0.30, 0.05, 0.01,
                                         format="%.1f%%")
                effect_size = st.slider("Effect size to detect (relative):", 
                                       0.05, 0.50, 0.20, 0.05,
                                       format="%.0f%%")
                sample_size = st.number_input("Sample size per group:", 
                                             value=1000, step=50)
                sig_level = st.selectbox("Significance level:", 
                                        [0.05, 0.01, 0.10], key="power_calc_alpha")
                test_type = st.radio("Test type:", ["Two-sided", "One-sided"], key="power_calc_test")
            
            # Calculate statistical power
            p1 = baseline_rate
            p2 = baseline_rate * (1 + effect_size)
            
            # Use normal approximation
            if test_type == "Two-sided":
                z_alpha = stats.norm.ppf(1 - sig_level/2)
            else:
                z_alpha = stats.norm.ppf(1 - sig_level)
            
            se_null = np.sqrt(2 * p1 * (1 - p1) / sample_size)
            se_alt = np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / sample_size)
            
            critical_value = z_alpha * se_null
            z_power = (critical_value - (p2 - p1)) / se_alt
            power = 1 - stats.norm.cdf(z_power)
            
            with col2:
                st.markdown("**📈 Results:**")
                
                power_percent = power * 100
                st.metric("Statistical Power", f"{power_percent:.1f}%")
                
                # Power interpretation
                if power >= 0.8:
                    power_status = "✅ Excellent"
                    power_color = "success"
                elif power >= 0.7:
                    power_status = "⚠️ Acceptable"
                    power_color = "warning"
                else:
                    power_status = "❌ Too Low"
                    power_color = "error"
                
                st.markdown(f"**Power Assessment:** {power_status}")
                
                # Expected outcomes
                expected_control = sample_size * p1
                expected_treatment = sample_size * p2
                
                getattr(st, power_color)(f'''
                **📊 Expected Outcomes:**
                - Control conversions: ~{expected_control:.0f}
                - Treatment conversions: ~{expected_treatment:.0f}
                - Absolute lift: {p2 - p1:.2%}
                - Effect size: {effect_size:.0%}
                
                **🎯 Power Interpretation:**
                - {power_percent:.1f}% chance of detecting the effect if it exists
                - {(1-power)*100:.1f}% chance of missing a true effect (Type II error)
                ''')
        
        elif calc_type == "Minimum Detectable Effect":
            with col1:
                st.markdown("**📊 Test Parameters:**")
                
                baseline_rate = st.slider("Baseline conversion rate:", 
                                         0.01, 0.30, 0.05, 0.01,
                                         format="%.1f%%", key="mde_baseline")
                sample_size = st.number_input("Sample size per group:", 
                                             value=1000, step=50, key="mde_sample")
                desired_power = st.slider("Desired power:", 
                                         0.70, 0.95, 0.80, 0.05,
                                         format="%.0f%%", key="mde_power")
                sig_level = st.selectbox("Significance level:", 
                                        [0.05, 0.01, 0.10], key="mde_alpha")
                test_type = st.radio("Test type:", ["Two-sided", "One-sided"], key="mde_test")
            
            # Calculate minimum detectable effect
            p1 = baseline_rate
            
            if test_type == "Two-sided":
                z_alpha = stats.norm.ppf(1 - sig_level/2)
            else:
                z_alpha = stats.norm.ppf(1 - sig_level)
            
            z_beta = stats.norm.ppf(desired_power)
            
            # Solve for minimum detectable effect using iterative approach
            effects = np.linspace(0.01, 1.0, 1000)
            min_effect = None
            
            for effect in effects:
                p2 = p1 * (1 + effect)
                se_null = np.sqrt(2 * p1 * (1 - p1) / sample_size)
                se_alt = np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / sample_size)
                
                critical_value = z_alpha * se_null
                z_power_calc = (critical_value - (p2 - p1)) / se_alt
                power_calc = 1 - stats.norm.cdf(z_power_calc)
                
                if power_calc >= desired_power:
                    min_effect = effect
                    break
            
            if min_effect is None:
                min_effect = 1.0  # fallback
            
            with col2:
                st.markdown("**📈 Results:**")
                
                st.metric("Minimum Detectable Effect", f"{min_effect:.1%}")
                
                p2_mde = p1 * (1 + min_effect)
                absolute_lift = p2_mde - p1
                
                # MDE interpretation
                if min_effect <= 0.1:
                    mde_status = "✅ Highly Sensitive"
                    mde_color = "success"
                elif min_effect <= 0.2:
                    mde_status = "⚠️ Moderately Sensitive"
                    mde_color = "warning"
                else:
                    mde_status = "❌ Low Sensitivity"
                    mde_color = "error"
                
                st.markdown(f"**Sensitivity Assessment:** {mde_status}")
                
                getattr(st, mde_color)(f'''
                **📊 Effect Details:**
                - Baseline rate: {p1:.1%}
                - Minimum detectable rate: {p2_mde:.1%}
                - Absolute lift: {absolute_lift:.2%}
                - Relative lift: {min_effect:.1%}
                
                **🎯 Practical Meaning:**
                - Can detect effects of {min_effect:.1%} or larger
                - Smaller effects will likely be missed
                - Consider increasing sample size for smaller effects
                ''')
        
        # Power Curves Visualization
        st.markdown("### 📊 Power Analysis Visualization")
        
        # Generate power curves for different scenarios
        sample_sizes = np.arange(100, 5000, 100)
        effect_sizes = [0.1, 0.2, 0.3, 0.5]
        
        fig = go.Figure()
        
        for effect in effect_sizes:
            powers = []
            for n in sample_sizes:
                # Calculate power for each sample size
                p1 = 0.05  # Baseline 5%
                p2 = p1 * (1 + effect)
                
                z_alpha = stats.norm.ppf(1 - 0.05/2)  # Two-sided, α=0.05
                
                se_null = np.sqrt(2 * p1 * (1 - p1) / n)
                se_alt = np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / n)
                
                critical_value = z_alpha * se_null
                z_power = (critical_value - (p2 - p1)) / se_alt
                power = 1 - stats.norm.cdf(z_power)
                
                powers.append(power)
            
            fig.add_trace(go.Scatter(x=sample_sizes, y=powers, mode='lines',
                                    name=f'{effect:.0%} lift',
                                    line=dict(width=2)))
        
        # Add 80% power line
        fig.add_hline(y=0.8, line_dash="dash", line_color="red",
                     annotation_text="80% Power (Standard)")
        
        fig.update_layout(
            title="Power Curves: Sample Size vs Statistical Power",
            xaxis_title="Sample Size per Group",
            yaxis_title="Statistical Power",
            yaxis_tickformat=".0%",
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Effect Size Guidelines
        st.markdown("""
        ### 📏 Effect Size: Statistical vs Practical Significance
        
        **Cohen's Guidelines (General):**
        - Small: d = 0.2 (Hard to notice)
        - Medium: d = 0.5 (Visible to careful observer)
        - Large: d = 0.8 (Obvious to casual observer)
        
        **Business Context Matters:**
        - 0.1% conversion lift on 1B users = 1M extra conversions
        - 10% lift on 100 users = 10 extra conversions
        
        **Industry Benchmarks:**
        - E-commerce conversion: 5-10% relative lift is meaningful
        - SaaS churn reduction: 1% absolute reduction is huge
        - Email CTR: 20% relative improvement is significant
        """)
        
        # Bayesian vs Frequentist
        with st.expander("🔮 Modern Approaches: Bayesian A/B Testing"):
            st.markdown("""
            ### The Bayesian Alternative
            
            **Frequentist (Traditional):**
            - Fixed sample size
            - Binary decision (significant/not)
            - P-values and confidence intervals
            - Can't peek at results
            
            **Bayesian:**
            - Continuous monitoring allowed
            - Probability of being best
            - Credible intervals
            - Incorporates prior knowledge
            
            **Bayesian Advantages:**
            1. **Early Stopping:** Can stop when confident enough
            2. **Intuitive:** "95% chance A is better than B"
            3. **Multiple Variants:** Easy comparison of many options
            4. **Risk Quantification:** Expected loss from wrong choice
            
            **When to Use Bayesian:**
            - Continuous optimization (not one-off tests)
            - Multiple variants to test
            - Want to stop early if clear winner
            - Have good prior information
            
            **Industry Adoption:**
            - **Google:** Bayesian for ad optimization
            - **Netflix:** Bayesian for content recommendations
            - **Uber:** Bayesian for pricing algorithms
            """)
        
        # Real-World Case Studies - COMMENTED OUT TO AVOID COPYRIGHT ISSUES
        # st.markdown("### 🏆 Case Studies: Inference in Action")
        # 
        # case = st.selectbox(
        #     "Select a case study:",
        #     ["Netflix Thumbnail Testing", "Amazon One-Click Patent", "Microsoft Bing Revenue"]
        # )
        # 
        # if case == "Netflix Thumbnail Testing":
        #     st.markdown("""
        #     #### 📺 Netflix: The $1 Billion Thumbnail
        #     
        #     **Challenge:** Which thumbnail makes users click?
        #     
        #     **Approach:**
        #     - Test 10-20 thumbnails per show
        #     - Millions of users = massive sample sizes
        #     - Contextual bandits (advanced A/B testing)
        #     
        #     **Key Insights:**
        #     1. **Effect Sizes:** 2-3% improvement in click rate = massive impact
        #     2. **Personalization:** Different thumbnails for different segments
        #     3. **Speed:** Tests conclude in hours, not weeks
        #     
        #     **Results:**
        #     - 30% improvement in engagement
        #     - Billions in retained revenue from reduced churn
        #     
        #     **Lesson:** Small improvements × large scale = huge impact
        #     """)
        # 
        # elif case == "Amazon One-Click Patent":
        #     st.markdown("""
        #     #### 🛒 Amazon: The One-Click Revolution
        #     
        #     **Hypothesis:** Reducing friction increases conversions
        #     
        #     **Test Design:**
        #     - A: Traditional multi-step checkout
        #     - B: One-click purchase
        #     
        #     **Results:**
        #     - 5% increase in conversion rate
        #     - On $100B sales = $5B additional revenue
        #     
        #     **Statistical Considerations:**
        #     1. **Sample Size:** Tested on small segment first
        #     2. **Confounders:** Account for user types, products
        #     3. **Long-term Effects:** Monitored return rates
        #     
        #     **Impact:**
        #     - Patent worth billions
        #     - Industry-wide adoption of simplified checkouts
        #     
        #     **Lesson:** Test radical simplifications, not just incremental changes
        #     """)

    # Key Takeaways and Bridge to Next Module
    st.markdown("---")
    st.markdown("### 🎯 Key Takeaways from Inferential Statistics")
    
    st.success("""
    **🧠 What You've Mastered:**
    
    1. **Central Limit Theorem:** The foundation that makes inference from samples possible
    2. **Confidence Intervals:** Quantifying uncertainty in estimates with practical bounds
    3. **Hypothesis Testing:** The scientific method for business decisions
    4. **Statistical Tests:** Choosing and applying the right test for your data
    5. **Power & Effect Size:** Designing experiments that balance statistical and practical significance
    
    **🔑 Core Insight:** Inferential statistics transforms samples into population insights, 
    enabling data-driven decisions despite uncertainty. It's the bridge from "what we observed" 
    to "what we can conclude."
    """)
    
    # Business Decision Framework
    st.markdown("""
    ### 💼 Your Statistical Decision Framework
    
    **Before the Test:**
    1. Define success metrics clearly
    2. Calculate required sample size
    3. Set significance and power levels
    4. Plan for multiple testing corrections
    
    **During the Test:**
    1. Monitor data quality
    2. Check assumptions
    3. Resist peeking (unless Bayesian)
    4. Document any changes
    
    **After the Test:**
    1. Report confidence intervals, not just p-values
    2. Calculate effect sizes
    3. Consider practical significance
    4. Plan for implementation and monitoring
    """)
    
    # Bridge to Regression
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                border-radius: 15px; padding: 1.5rem; margin: 1rem 0; 
                border-left: 5px solid #4a90e2;">
        <h3 style="color: #2a5298; font-size: 1.2rem;">➡️ Bridge to Regression: From Testing to Modeling</h3>
        <p style="font-size: 0.95rem; line-height: 1.6;">
            <strong>You've mastered comparing groups and testing hypotheses.</strong> 
            You can determine if marketing campaigns work, if quality meets standards, 
            and if customer segments differ significantly.
        </p>
        <p style="font-size: 0.95rem; line-height: 1.6;">
            <strong>Next challenge:</strong> What if you need to understand relationships? 
            How does price affect demand? Can you predict sales from advertising spend? 
            What factors drive customer satisfaction?
        </p>
        <p style="font-size: 0.95rem; line-height: 1.6;">
            <strong>Regression analysis</strong> extends inference to model relationships between variables. 
            It's your gateway to prediction, optimization, and ultimately, machine learning.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: rgba(255,255,255,0.05); border-radius: 15px;">
        <h4 style="color: #4a90e2; font-size: 1.1rem;">🔬 Inferential Statistics: From Samples to Populations</h4>
        <p style="font-size: 0.9rem; color: #87ceeb;">You've learned to make confident decisions from limited data. Ready to model relationships?</p>
        <div style="margin-top: 10px; font-size: 1.2rem;">🌊 📊 🎯</div>
    </div>
    """, unsafe_allow_html=True)