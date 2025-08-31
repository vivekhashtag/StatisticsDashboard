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
                vertical_spacing=0.12,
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
            from scipy import stats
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
        
        # Comprehensive Confidence Interval Calculator
        st.markdown("### 🧮 Master Confidence Interval Calculator")
        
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
        
        # Interactive A/B Testing Simulator
        st.markdown("### 🚀 A/B Testing Command Center")
        
        test_scenario = st.selectbox(
            "Choose your A/B test scenario:",
            ["E-commerce Checkout Optimization",
             "SaaS Pricing Strategy",
             "Email Marketing Campaign",
             "Mobile App Feature Test"]
        )
        
        if test_scenario == "E-commerce Checkout Optimization":
            st.markdown("""
            **🛒 Scenario:** You've redesigned the checkout flow to reduce cart abandonment.
            The current checkout has a 65% completion rate. Can the new design beat it?
            """)
            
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
                
                test_type = st.radio("Test type:", 
                                    ["Two-tailed (different)", "One-tailed (better)"])
            
            # Calculate test statistics
            control_rate = control_conversions / control_visitors
            treatment_rate = treatment_conversions / treatment_visitors
            
            # Pooled proportion for standard error
            pooled_prop = (control_conversions + treatment_conversions) / (control_visitors + treatment_visitors)
            se = np.sqrt(pooled_prop * (1 - pooled_prop) * (1/control_visitors + 1/treatment_visitors))
            
            # Z-statistic
            z_stat = (treatment_rate - control_rate) / se
            
            # P-value
            if test_type == "Two-tailed (different)":
                p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
            else:
                p_value = 1 - stats.norm.cdf(z_stat)
            
            # Effect size (Cohen's h for proportions)
            cohens_h = 2 * (np.arcsin(np.sqrt(treatment_rate)) - np.arcsin(np.sqrt(control_rate)))
            
            # Confidence interval for difference
            z_critical = stats.norm.ppf(1 - significance_level/2) if test_type == "Two-tailed (different)" else \
                        stats.norm.ppf(1 - significance_level)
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
                    
                    z_alpha = stats.norm.ppf(1 - significance_level/2) if test_type == "Two-tailed (different)" else \
                             stats.norm.ppf(1 - significance_level)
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
        
        # Shade rejection region
        if test_type == "Two-tailed (different)":
            x_reject_left = x_range[x_range < -z_critical]
            y_reject_left = stats.norm.pdf(x_reject_left, 0, 1)
            x_reject_right = x_range[x_range > z_critical]
            y_reject_right = stats.norm.pdf(x_reject_right, 0, 1)
            
            fig.add_trace(go.Scatter(x=x_reject_left, y=y_reject_left, 
                                    fill='tozeroy', mode='lines',
                                    name='Rejection Region',
                                    line=dict(color='red', width=0),
                                    fillcolor='rgba(255,0,0,0.2)'))
            fig.add_trace(go.Scatter(x=x_reject_right, y=y_reject_right, 
                                    fill='tozeroy', mode='lines',
                                    name='',
                                    line=dict(color='red', width=0),
                                    fillcolor='rgba(255,0,0,0.2)',
                                    showlegend=False))
        else:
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
        
        # Add critical values
        if test_type == "Two-tailed (different)":
            fig.add_vline(x=-z_critical, line_dash="dot", line_color="red",
                         annotation_text=f"Critical = {-z_critical:.3f}")
            fig.add_vline(x=z_critical, line_dash="dot", line_color="red",
                         annotation_text=f"Critical = {z_critical:.3f}")
        else:
            fig.add_vline(x=z_critical, line_dash="dot", line_color="red",
                         annotation_text=f"Critical = {z_critical:.3f}")
        
        fig.update_layout(
            title=f"Hypothesis Test: {test_type} (α = {significance_level})",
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
        st.markdown("#### 🔬 Specific Statistical Tests")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">The Right Test for the Right Question</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                Statistical tests are tools in your analysis toolkit. Like using the right tool for a job, 
                choosing the right test depends on your data type, sample size, and business question. 
                This section provides a comprehensive guide to the most important tests in business analytics.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Test Selection Decision Tree
        st.markdown("""
        ### 🎯 Statistical Test Selection Guide
        
        **Answer these questions to find your test:**
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            data_type = st.selectbox("What type of data?", 
                                    ["Continuous (measurements)", "Categorical (categories)"])
            
            if data_type == "Continuous (measurements)":
                n_groups = st.selectbox("How many groups?", 
                                       ["One group", "Two groups", "Three or more groups"])
                if n_groups == "Two groups":
                    paired = st.selectbox("Are groups paired/matched?", 
                                        ["Independent groups", "Paired/matched groups"])
            else:
                test_goal = st.selectbox("What are you testing?", 
                                        ["Goodness of fit", "Independence", "Homogeneity"])
        
        with col2:
            st.markdown("**📊 Recommended Test:**")
            
            if data_type == "Continuous (measurements)":
                if n_groups == "One group":
                    st.success("**One-Sample t-test**")
                    st.info("Compare a sample mean to a known value")
                elif n_groups == "Two groups":
                    if paired == "Independent groups":
                        st.success("**Two-Sample t-test**")
                        st.info("Compare means of two independent groups")
                    else:
                        st.success("**Paired t-test**")
                        st.info("Compare means of matched pairs")
                else:
                    st.success("**One-Way ANOVA**")
                    st.info("Compare means across multiple groups")
            else:
                if test_goal == "Goodness of fit":
                    st.success("**Chi-Square Goodness of Fit**")
                    st.info("Test if data follows expected distribution")
                elif test_goal == "Independence":
                    st.success("**Chi-Square Test of Independence**")
                    st.info("Test if two categorical variables are related")
                else:
                    st.success("**Chi-Square Test of Homogeneity**")
                    st.info("Test if distributions are same across groups")
        
        # Interactive Test Implementation
        st.markdown("---")
        st.markdown("### 🧮 Interactive Statistical Test Calculator")
        
        test_choice = st.selectbox(
            "Select a test to perform:",
            ["Two-Sample t-test", "Paired t-test", "One-Way ANOVA", 
             "Chi-Square Independence", "Mann-Whitney U (Non-parametric)"]
        )
        
        if test_choice == "Two-Sample t-test":
            st.markdown("""
            #### 📊 Two-Sample t-test
            **Use Case:** Compare average customer satisfaction between two store locations
            """)
            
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
                        st.success(f"""
                        ✅ **Significant Difference** (p = {p_value:.4f} < {alpha})
                        
                        Group A performs significantly better than Group B.
                        """)
                    else:
                        st.info(f"""
                        ❓ **No Significant Difference** (p = {p_value:.4f} ≥ {alpha})
                        
                        Insufficient evidence for a difference between groups.
                        """)
                    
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
            st.markdown("""
            #### 📊 One-Way ANOVA
            **Use Case:** Compare sales performance across multiple regions
            """)
            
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
                        st.success(f"""
                        ✅ **Significant Difference** (p = {p_value:.4f} < {alpha_anova})
                        
                        At least one group differs significantly from the others.
                        Post-hoc tests recommended to identify which groups differ.
                        """)
                        
                        # Tukey HSD post-hoc test
                        from scipy.stats import tukey_hsd
                        
                        res = tukey_hsd(g1, g2, g3)
                        
                        st.markdown("**Post-hoc Analysis (Tukey HSD):**")
                        st.write(res)
                        
                    else:
                        st.info(f"""
                        ❓ **No Significant Difference** (p = {p_value:.4f} ≥ {alpha_anova})
                        
                        No evidence of differences between groups.
                        """)
                    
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
                                         format="%.1%")
                min_effect = st.slider("Minimum effect to detect (relative):", 
                                       0.05, 0.50, 0.20, 0.05,
                                       format="%.0%")
                desired_power = st.slider("Desired power:", 
                                         0.70, 0.95, 0.80, 0.05,
                                         format="%.0%")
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
                
                st.info(f"""
                **📊 Expected Outcomes:**
                - Control conversions: ~{expected_control:.0f}
                - Treatment conversions: ~{expected_treatment:.0f}
                - Absolute lift: {p2 - p1:.2%}
                - Conversions gained: ~{expected_lift:.0f}
                
                **⚠️ Important:** This assumes:
                - No peeking (wait for full sample)
                - Stable conversion rates
                - No external factors
                """)
        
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
        
        # Real-World Case Studies
        st.markdown("### 🏆 Case Studies: Inference in Action")
        
        case = st.selectbox(
            "Select a case study:",
            ["Netflix Thumbnail Testing", "Amazon One-Click Patent", "Microsoft Bing Revenue"]
        )
        
        if case == "Netflix Thumbnail Testing":
            st.markdown("""
            #### 📺 Netflix: The $1 Billion Thumbnail
            
            **Challenge:** Which thumbnail makes users click?
            
            **Approach:**
            - Test 10-20 thumbnails per show
            - Millions of users = massive sample sizes
            - Contextual bandits (advanced A/B testing)
            
            **Key Insights:**
            1. **Effect Sizes:** 2-3% improvement in click rate = massive impact
            2. **Personalization:** Different thumbnails for different segments
            3. **Speed:** Tests conclude in hours, not weeks
            
            **Results:**
            - 30% improvement in engagement
            - Billions in retained revenue from reduced churn
            
            **Lesson:** Small improvements × large scale = huge impact
            """)
        
        elif case == "Amazon One-Click Patent":
            st.markdown("""
            #### 🛒 Amazon: The One-Click Revolution
            
            **Hypothesis:** Reducing friction increases conversions
            
            **Test Design:**
            - A: Traditional multi-step checkout
            - B: One-click purchase
            
            **Results:**
            - 5% increase in conversion rate
            - On $100B sales = $5B additional revenue
            
            **Statistical Considerations:**
            1. **Sample Size:** Tested on small segment first
            2. **Confounders:** Account for user types, products
            3. **Long-term Effects:** Monitored return rates
            
            **Impact:**
            - Patent worth billions
            - Industry-wide adoption of simplified checkouts
            
            **Lesson:** Test radical simplifications, not just incremental changes
            """)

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