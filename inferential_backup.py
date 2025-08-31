import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from scipy import stats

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
        <p>Making Data-Driven Decisions with Confidence</p>
    </div>
    """, unsafe_allow_html=True)

    # Navigation handled by main app

    st.markdown("---")

    # Main content
    st.markdown("#### 🎯 Module Overview")

    st.info("""
    **Welcome to Inferential Statistics!**

    This module will teach you how to:
    - Draw conclusions about populations from samples
    - Test hypotheses scientifically
    - Build confidence intervals
    - Make decisions with quantified uncertainty
    """)

    # Core Topics (5 Subsections)
    st.markdown("##### 📚 Core Topics (5 Key Areas)")

    tabs = st.tabs(["Foundation", "Estimation", "Hypothesis Testing", "Specific Tests", "Advanced"])

    with tabs[0]:
        st.markdown("""
        **Foundation Concepts**
        - Central Limit Theorem (CLT)
        - Sampling distributions
        - Standard error
        - Why inference works mathematically
        """)

    with tabs[1]:
        st.markdown("""
        **Estimation & Confidence Intervals**
        - Mean-based estimation
        - Variance-based estimation
        - Proportion-based estimation
        - Confidence interval construction
        """)

    with tabs[2]:
        st.markdown("""
        **Hypothesis Testing Framework**
        - Null vs Alternative hypotheses
        - Test statistics & p-values
        - Type I & Type II errors
        - Statistical vs practical significance
        """)

    with tabs[3]:
        st.markdown("""
        **Specific Tests**
        - One-sample & two-sample t-tests
        - Chi-square tests
        - ANOVA (one-way, two-way)
        - Non-parametric alternatives
        """)

    with tabs[4]:
        st.markdown("""
        **Advanced Topics**
        - Power analysis
        - Effect size calculation
        - Sample size determination
        - Multiple testing corrections
        """)

    # Comprehensive Inferential Statistics Content
    st.markdown("---")
    st.markdown("##### 🎮 Interactive Learning: Master Inferential Statistics")

    # Enhanced tabs with comprehensive content
    tabs = st.tabs(["🏗️ Foundation", "📊 Estimation", "🧪 Hypothesis Testing", "🔬 Specific Tests", "⚡ Advanced"])

    with tabs[0]:
        st.markdown("#### 🏗️ Foundation: Central Limit Theorem")
    
        st.markdown("""
        **The Magic of the Central Limit Theorem:**
    
        The CLT is the foundation that makes inferential statistics possible. It tells us that 
        sample means will be normally distributed, even if the original data isn't normal!
        """)
    
        col1, col2 = st.columns(2)
    
        with col1:
            # CLT demonstration controls
            st.markdown("**🎛️ Experiment Controls:**")
            sample_size = st.slider("Sample size (n):", 5, 100, 30)
            n_samples = st.slider("Number of samples:", 100, 1000, 500)
        
            distribution_type = st.selectbox("Population distribution:", 
                                           ["Exponential (Highly Skewed)", "Uniform (Flat)", "Normal (Bell Curve)"])
    
        # Generate samples based on distribution type
        np.random.seed(42)
        sample_means = []
    
        for _ in range(n_samples):
            if distribution_type == "Exponential (Highly Skewed)":
                sample = np.random.exponential(scale=2, size=sample_size)
                true_mean = 2
                true_std = 2
            elif distribution_type == "Uniform (Flat)":
                sample = np.random.uniform(0, 4, size=sample_size)
                true_mean = 2
                true_std = 4/np.sqrt(12)  # Standard deviation of uniform distribution
            else:  # Normal
                sample = np.random.normal(2, 1, size=sample_size)
                true_mean = 2
                true_std = 1
            
            sample_means.append(np.mean(sample))
    
        theoretical_se = true_std / np.sqrt(sample_size)
    
        with col2:
            # Display results
            st.markdown("**📊 Results:**")
            col2a, col2b, col2c = st.columns(3)
            with col2a:
                st.metric("Mean of Sample Means", f"{np.mean(sample_means):.3f}")
            with col2b:
                st.metric("Std of Sample Means", f"{np.std(sample_means):.3f}")
            with col2c:
                st.metric("Theoretical SE", f"{theoretical_se:.3f}")
    
        # Plot sampling distribution
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=sample_means, nbinsx=30, name="Sample Means", marker_color='#4a90e2'))
        fig.add_vline(x=true_mean, line_dash="dash", line_color="red", annotation_text="True Mean")
        fig.update_layout(
            title=f"Sampling Distribution of Means (n={sample_size}, {distribution_type})",
            xaxis_title="Sample Mean",
            yaxis_title="Frequency",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
        if sample_size >= 30:
            st.success("""
            ✅ **Central Limit Theorem in Action:** With n≥30, the sampling distribution is approximately 
            normal regardless of the original population distribution!
            """)
        else:
            st.warning("""
            ⚠️ **Sample Size Note:** For small samples (n<30), the CLT effect is weaker. 
            Try increasing the sample size to see the magic happen!
            """)

    with tabs[1]:
        st.markdown("#### 📊 Estimation & Confidence Intervals")
    
        st.markdown("""
        **From Sample to Population:**
    
        We rarely have access to entire populations. Estimation helps us make educated guesses 
        about population parameters based on our sample data.
        """)
    
        # Interactive confidence interval calculator
        st.markdown("##### 🎯 Confidence Interval Calculator")
    
        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("**Sample Data Input:**")
            sample_mean = st.number_input("Sample mean:", 0.0, 1000.0, 50.0, 1.0)
            sample_std = st.number_input("Sample standard deviation:", 0.1, 100.0, 10.0, 0.1)
            sample_n = st.number_input("Sample size:", 3, 1000, 30, 1)
            confidence_level = st.slider("Confidence level:", 0.90, 0.99, 0.95, 0.01)
        
        with col2:
            # Calculate confidence interval
            if sample_n < 30:
                # Use t-distribution for small samples
                from scipy import stats
                t_critical = stats.t.ppf((1 + confidence_level) / 2, sample_n - 1)
                margin_error = t_critical * (sample_std / np.sqrt(sample_n))
                dist_type = "t-distribution"
            else:
                # Use z-distribution for large samples
                z_critical = stats.norm.ppf((1 + confidence_level) / 2)
                margin_error = z_critical * (sample_std / np.sqrt(sample_n))
                dist_type = "normal distribution"
        
            lower_bound = sample_mean - margin_error
            upper_bound = sample_mean + margin_error
        
            st.markdown("**📊 Results:**")
            st.metric("Confidence Interval", f"[{lower_bound:.2f}, {upper_bound:.2f}]")
            st.metric("Margin of Error", f"±{margin_error:.2f}")
            st.metric("Distribution Used", dist_type)
        
            if confidence_level == 0.95:
                interpretation = "We are 95% confident the true population mean falls in this range"
            elif confidence_level == 0.99:
                interpretation = "We are 99% confident the true population mean falls in this range"
            else:
                interpretation = f"We are {confidence_level:.0%} confident the true population mean falls in this range"
        
            st.info(f"**Interpretation:** {interpretation}")
    
        # Visual representation
        st.markdown("##### 📊 Visual Confidence Interval")
    
        x_range = np.linspace(sample_mean - 4*margin_error, sample_mean + 4*margin_error, 1000)
        y_normal = stats.norm.pdf(x_range, sample_mean, sample_std/np.sqrt(sample_n))
    
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_range, y=y_normal, mode='lines', name='Sampling Distribution', 
                                line=dict(color='#4a90e2', width=2)))
    
        # Shade confidence interval
        x_ci = x_range[(x_range >= lower_bound) & (x_range <= upper_bound)]
        y_ci = stats.norm.pdf(x_ci, sample_mean, sample_std/np.sqrt(sample_n))
        fig.add_trace(go.Scatter(x=x_ci, y=y_ci, fill='tonexty', mode='lines', 
                                name=f'{confidence_level:.0%} CI', 
                                line=dict(color='rgba(74, 144, 226, 0.3)')))
    
        fig.add_vline(x=sample_mean, line_dash="dash", line_color="red", annotation_text="Sample Mean")
        fig.update_layout(title="Confidence Interval Visualization", 
                         xaxis_title="Value", yaxis_title="Probability Density", height=400)
        st.plotly_chart(fig, use_container_width=True)

    with tabs[2]:
        st.markdown("#### 🧪 Hypothesis Testing Framework")
    
        st.markdown("""
        **Scientific Decision Making:**
    
        Hypothesis testing provides a systematic way to make decisions based on data. 
        It's the foundation of A/B testing, quality control, and scientific research.
        """)
    
        # Interactive hypothesis test simulator
        st.markdown("##### 🔬 Hypothesis Test Simulator")
    
        test_scenario = st.selectbox("Choose a business scenario:", 
                                    ["New Marketing Campaign", "Quality Control Check", "Product Performance"])
    
        if test_scenario == "New Marketing Campaign":
            st.markdown("**📧 Email Campaign A/B Test**")
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**Test Setup:**")
                null_hypothesis = "New campaign has same conversion rate as old (5%)"
                alt_hypothesis = "New campaign has different conversion rate"
            
                st.write(f"**H₀:** {null_hypothesis}")
                st.write(f"**H₁:** {alt_hypothesis}")
            
                # Test parameters
                sample_size = st.number_input("Sample size (emails sent):", 100, 10000, 1000, 100)
                observed_conversions = st.number_input("Observed conversions:", 0, sample_size, 60, 1)
                significance_level = st.selectbox("Significance level (α):", [0.05, 0.01, 0.10], index=0)
        
            with col2:
                # Calculate test results
                null_rate = 0.05
                observed_rate = observed_conversions / sample_size
            
                # Z-test for proportion
                z_stat = (observed_rate - null_rate) / np.sqrt(null_rate * (1 - null_rate) / sample_size)
                p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))  # Two-tailed test
            
                st.markdown("**📊 Test Results:**")
                st.metric("Observed Rate", f"{observed_rate:.3%}")
                st.metric("Z-statistic", f"{z_stat:.3f}")
                st.metric("p-value", f"{p_value:.4f}")
            
                if p_value < significance_level:
                    st.success(f"✅ **Reject H₀** (p < {significance_level}): Significant difference detected!")
                    if observed_rate > null_rate:
                        st.info("💡 **Business Decision:** New campaign performs better - implement it!")
                    else:
                        st.warning("💡 **Business Decision:** New campaign performs worse - stick with old one.")
                else:
                    st.info(f"❓ **Fail to reject H₀** (p ≥ {significance_level}): No significant difference.")
                    st.info("💡 **Business Decision:** No clear winner - consider running longer test.")
    
        # Error types explanation
        st.markdown("---")
        st.markdown("##### ⚠️ Understanding Type I & Type II Errors")
    
        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("""
            <div style="background: rgba(255,100,100,0.1); padding: 1rem; border-radius: 10px; border-left: 5px solid #ff6b6b;">
                <h4>🚨 Type I Error (False Positive)</h4>
                <p><strong>What:</strong> Rejecting H₀ when it's actually true</p>
                <p><strong>Business Example:</strong> Thinking new campaign is better when it's not</p>
                <p><strong>Probability:</strong> α (significance level)</p>
                <p><strong>Consequence:</strong> Implement inferior solution</p>
            </div>
            """, unsafe_allow_html=True)
    
        with col2:
            st.markdown("""
            <div style="background: rgba(255,165,0,0.1); padding: 1rem; border-radius: 10px; border-left: 5px solid #ffa500;">
                <h4>⚠️ Type II Error (False Negative)</h4>
                <p><strong>What:</strong> Failing to reject H₀ when it's actually false</p>
                <p><strong>Business Example:</strong> Missing that new campaign is actually better</p>
                <p><strong>Probability:</strong> β (depends on effect size & sample size)</p>
                <p><strong>Consequence:</strong> Miss opportunity for improvement</p>
            </div>
            """, unsafe_allow_html=True)

    with tabs[3]:
        st.markdown("#### 🔬 Specific Statistical Tests")
    
        st.markdown("""
        **The Right Test for the Right Question:**
    
        Different business questions require different statistical tests. 
        Here are the most common tests you'll use in practice.
        """)
    
        test_selector = st.selectbox("Choose a statistical test to explore:", 
                                    ["One-Sample t-test", "Two-Sample t-test", "Chi-Square Test", "ANOVA"])
    
        if test_selector == "One-Sample t-test":
            st.markdown("##### 🎯 One-Sample t-test: Comparing to a Target")
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**When to use:** Compare sample mean to a known target value")
                st.markdown("**Examples:** Does our process meet quality standard? Is average response time acceptable?")
            
                # Test parameters
                target_value = st.number_input("Target/Standard value:", 0.0, 100.0, 10.0, 0.1)
                sample_data_input = st.text_area("Sample data (comma-separated):", 
                                               "9.8, 10.2, 9.9, 10.1, 9.7, 10.3, 10.0, 9.8, 10.1, 9.9")
            
                try:
                    sample_data = np.array([float(x.strip()) for x in sample_data_input.split(',')])
                
                    # Perform one-sample t-test
                    t_stat, p_value = stats.ttest_1samp(sample_data, target_value)
                
                    with col2:
                        st.markdown("**📊 Test Results:**")
                        st.metric("Sample Mean", f"{np.mean(sample_data):.3f}")
                        st.metric("Sample Std Dev", f"{np.std(sample_data, ddof=1):.3f}")
                        st.metric("t-statistic", f"{t_stat:.3f}")
                        st.metric("p-value", f"{p_value:.4f}")
                    
                        if p_value < 0.05:
                            st.success("✅ **Significant difference from target** (p < 0.05)")
                        else:
                            st.info("❓ **No significant difference from target** (p ≥ 0.05)")
                        
                except ValueError:
                    st.error("Please enter valid numeric data separated by commas")
    
        elif test_selector == "Chi-Square Test":
            st.markdown("##### 🎲 Chi-Square Test: Testing Independence")
        
            st.markdown("**When to use:** Test if two categorical variables are independent")
            st.markdown("**Examples:** Is customer segment related to product preference? Does marketing channel affect conversion?")
        
            # Example contingency table
            st.markdown("**📊 Example: Marketing Channel vs Conversion**")
        
            # Create sample data
            data_dict = {
                "Email": {"Converted": 45, "Not Converted": 255},
                "Social Media": {"Converted": 38, "Not Converted": 262},
                "Direct": {"Converted": 52, "Not Converted": 248}
            }
        
            # Convert to contingency table
            contingency_table = np.array([[data_dict[channel][outcome] for channel in data_dict.keys()] 
                                         for outcome in ["Converted", "Not Converted"]])
        
            # Display table
            df_display = pd.DataFrame(data_dict, index=["Converted", "Not Converted"])
            st.dataframe(df_display)
        
            # Perform chi-square test
            chi2_stat, p_value, dof, expected = stats.chi2_contingency(contingency_table)
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**📊 Test Results:**")
                st.metric("Chi-square statistic", f"{chi2_stat:.3f}")
                st.metric("p-value", f"{p_value:.4f}")
                st.metric("Degrees of freedom", f"{dof}")
        
            with col2:
                if p_value < 0.05:
                    st.success("✅ **Variables are dependent** (p < 0.05)\nMarketing channel affects conversion rate!")
                else:
                    st.info("❓ **No evidence of dependence** (p ≥ 0.05)\nMarketing channel doesn't significantly affect conversion.")

    with tabs[4]:
        st.markdown("#### ⚡ Advanced Topics: Power & Effect Size")
    
        st.markdown("""
        **Beyond p-values:**
    
        Statistical significance isn't everything. Effect size tells you how important 
        the difference is, and power analysis helps you design better experiments.
        """)
    
        # Power Analysis Calculator
        st.markdown("##### 💪 Statistical Power Analysis")
    
        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("**Power Analysis: How many samples do I need?**")
        
            effect_size_input = st.slider("Expected effect size (Cohen's d):", 0.1, 2.0, 0.5, 0.1)
            desired_power = st.slider("Desired statistical power:", 0.70, 0.95, 0.80, 0.05)
            alpha_level = st.selectbox("Significance level (α):", [0.05, 0.01, 0.10], index=0)
        
            # Calculate required sample size (approximate)
            z_alpha = stats.norm.ppf(1 - alpha_level/2)
            z_beta = stats.norm.ppf(desired_power)
            n_required = ((z_alpha + z_beta) / effect_size_input) ** 2
        
            st.metric("Required sample size per group", f"{int(np.ceil(n_required)):,}")
            st.metric("Total sample size needed", f"{int(np.ceil(2 * n_required)):,}")
    
        with col2:
            st.markdown("**📊 Effect Size Interpretation:**")
        
            if effect_size_input < 0.2:
                effect_interpretation = "Very Small - Practically negligible"
                color = "blue"
            elif effect_size_input < 0.5:
                effect_interpretation = "Small - Noticeable but minor"
                color = "green"
            elif effect_size_input < 0.8:
                effect_interpretation = "Medium - Moderate practical importance"
                color = "orange"
            else:
                effect_interpretation = "Large - Substantial practical importance"
                color = "red"
        
            st.markdown(f"**Effect Size:** {effect_interpretation}")
        
            # Power curve visualization
            sample_sizes = np.arange(10, 200, 10)
            powers = []
        
            for n in sample_sizes:
                z_observed = effect_size_input * np.sqrt(n/2)
                power = 1 - stats.norm.cdf(z_alpha - z_observed)
                powers.append(power)
        
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=sample_sizes, y=powers, mode='lines', 
                                    name='Power Curve', line=dict(color='#4a90e2', width=3)))
            fig.add_hline(y=desired_power, line_dash="dash", line_color="red", 
                          annotation_text=f"Desired Power ({desired_power})")
            fig.add_vline(x=n_required, line_dash="dash", line_color="green", 
                          annotation_text=f"Required n ({int(n_required)})")
            fig.update_layout(title="Statistical Power vs Sample Size", 
                             xaxis_title="Sample Size per Group", 
                             yaxis_title="Statistical Power", height=400)
            st.plotly_chart(fig, use_container_width=True)
    
        # Business Impact Framework
        st.markdown("---")
        st.markdown("##### 💼 Business Impact Framework")
    
        impact_scenario = st.selectbox("Choose business impact scenario:", 
                                      ["A/B Test ROI Analysis", "Quality Control Cost-Benefit"])
    
        if impact_scenario == "A/B Test ROI Analysis":
            st.markdown("**🎯 A/B Test Business Impact Calculator**")
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**Test Parameters:**")
                baseline_conversion = st.slider("Current conversion rate (%):", 1.0, 20.0, 5.0, 0.1) / 100
                expected_lift = st.slider("Expected improvement (%):", 5.0, 50.0, 20.0, 5.0) / 100
                monthly_traffic = st.number_input("Monthly visitors:", 1000, 1000000, 50000, 1000)
                revenue_per_conversion = st.number_input("Revenue per conversion ($):", 1, 1000, 50, 1)
        
            new_conversion = baseline_conversion * (1 + expected_lift)
        
            with col2:
                st.markdown("**💰 Business Impact:**")
            
                current_monthly_revenue = monthly_traffic * baseline_conversion * revenue_per_conversion
                new_monthly_revenue = monthly_traffic * new_conversion * revenue_per_conversion
                monthly_lift = new_monthly_revenue - current_monthly_revenue
                annual_lift = monthly_lift * 12
            
                st.metric("Current Monthly Revenue", f"${current_monthly_revenue:,.0f}")
                st.metric("Projected Monthly Revenue", f"${new_monthly_revenue:,.0f}")
                st.metric("Monthly Revenue Lift", f"${monthly_lift:,.0f}")
                st.metric("Annual Revenue Impact", f"${annual_lift:,.0f}")
            
                # Calculate required sample size for this effect
                cohen_d = (new_conversion - baseline_conversion) / np.sqrt(baseline_conversion * (1 - baseline_conversion))
                test_duration_days = int(np.ceil(2 * n_required / (monthly_traffic / 30)))
            
                st.info(f"""
                **📊 Test Requirements:**
                - Effect size (Cohen's d): {cohen_d:.3f}
                - Required test duration: ~{test_duration_days} days
                - Potential annual impact: ${annual_lift:,.0f}
                """)

    # Key Takeaways
    st.markdown("---")
    st.markdown("##### 🎯 Key Takeaways from Inferential Statistics")

    st.success("""
    **🧠 What You've Mastered:**

    1. **Central Limit Theorem:** The mathematical foundation that makes inference possible
    2. **Confidence Intervals:** Quantifying uncertainty in your estimates
    3. **Hypothesis Testing:** Making scientific, data-driven decisions
    4. **Statistical Tests:** Choosing and applying the right test for your question
    5. **Power & Effect Size:** Understanding practical vs statistical significance

    **🔑 Core Insight:** Inferential statistics bridges the gap between sample data and population conclusions, giving you the tools to make confident business decisions despite uncertainty.
    """)

    # Bridge to next module
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                padding: 1rem; border-radius: 10px; margin-bottom: 1.5rem; border-left: 4px solid #4a90e2;">
        <h3>➡️ Bridge to Regression: From Testing to Modeling</h3>
        <p><strong>You've mastered making decisions about single parameters.</strong> Inferential statistics taught you to test if a mean equals a target, or if two groups differ.</p>
        <p><strong>Next challenge:</strong> What about relationships between variables? How does advertising spend affect sales? Can we predict customer lifetime value from demographics?</p>
        <p><strong>Regression analysis</strong> extends your inferential skills to model and predict relationships between multiple variables. It's your final step before entering the world of machine learning.</p>
    </div>
    """, unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; color: #4a90e2;">
        <p>Part of the Statistics: Navigating Uncertainty Series</p>
    </div>
    """, unsafe_allow_html=True)