import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from sklearn.linear_model import LinearRegression

def show_regression_page():
    """
    Display the Regression Analysis page content.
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
            font-size: 1.8rem;
            margin-bottom: 0.3rem;
        }
    
        .main-header p {
            font-size: 0.9rem;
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
        <h1>📈 Regression Analysis</h1>
        <p>Modeling Relationships and Making Predictions</p>
    </div>
    """, unsafe_allow_html=True)

    # Navigation handled by main app

    st.markdown("---")

    # Main content
    st.markdown("## 🎯 Module Overview")

    st.info("""
    **Welcome to Regression Analysis!**

    This module will teach you how to:
    - Build predictive models
    - Understand relationships between variables
    - Evaluate model performance
    - Bridge from statistics to machine learning
    """)

    # Core Topics
    st.markdown("### 📚 Core Topics")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **1. Simple Linear Regression**
        - Correlation vs causation
        - Least squares method
        - R-squared interpretation
        - Model evaluation
    
        **2. Multiple Regression**
        - Multiple predictors
        - Feature selection
        - Multicollinearity
        - Model interpretation
        """)

    with col2:
        st.markdown("""
        **3. Model Diagnostics**
        - Residual analysis
        - Assumption checking
        - Outlier detection
        - Leverage points
    
        **4. Advanced Concepts**
        - Logistic regression intro
        - Polynomial regression
        - Regularization preview
        - Bridge to ML
        """)

    # Core Concepts Foundation
    st.markdown("---")
    st.markdown("### 🧠 Essential Concepts: Understanding Regression from the Ground Up")
    
    st.markdown("""
    Before diving into the interactive tools, let's understand the fundamental concepts that make regression analysis 
    such a powerful tool for business decision-making. These concepts form the foundation of predictive modeling 
    and will help you use regression effectively in real-world scenarios.
    """)

    # Fundamental Concepts Section - Logical Learning Sequence
    concept_col1, concept_col2 = st.columns(2)
    
    with concept_col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #4a90e2;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">🤔 What is Regression Trying to Address?</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>The Business Challenge:</strong> In the real world, we constantly face questions like "How much 
                will sales increase if we double our advertising spend?" or "What factors determine customer lifetime value?"
                These questions involve understanding relationships between variables and making predictions.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>The Regression Solution:</strong> Regression analysis helps us find mathematical relationships 
                between a dependent variable (what we want to predict, like sales) and independent variables (what we can 
                control, like advertising spend, price, seasonality). It's like finding the best-fitting line through a 
                cloud of data points, but with the power to handle multiple factors simultaneously.
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0; font-style: italic;">
                <strong>Why Regression Matters:</strong> Unlike simple correlations, regression quantifies relationships, 
                enables predictions, and helps businesses make data-driven decisions about resource allocation and strategy.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(135,206,235,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #87ceeb;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">⚖️ Correlation vs Causation: The Critical Distinction</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>Correlation</strong> means two variables move together - when one goes up, the other tends to go up 
                (or down). <strong>Causation</strong> means one variable directly causes changes in another. This distinction 
                is crucial because correlation can exist without causation.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>Famous Example:</strong> Ice cream sales and drowning incidents are correlated - both increase in 
                summer. But ice cream doesn't cause drowning; both are caused by hot weather and more people swimming. 
                In business, advertising spend might correlate with sales, but the causation could run both ways: more 
                advertising drives sales, but higher sales also enable more advertising spending.
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0; font-style: italic;">
                <strong>Regression's Role:</strong> Regression can measure correlation strength, but establishing causation 
                requires careful experimental design, domain knowledge, and often randomized controlled tests.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(42,82,152,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #2a5298;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">🔍 Residual Analysis: Checking Your Model's Health</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>What are Residuals?</strong> Residuals are the differences between what your model predicts and 
                what actually happened. If you predict sales of $100K but actual sales were $95K, your residual is -$5K. 
                These "leftover" differences tell you how well your model is performing.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>What Good Residuals Look Like:</strong> Ideally, residuals should be randomly scattered around zero 
                with no clear patterns. This suggests your model has captured the underlying relationship well, and the 
                remaining differences are just random noise.
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0; font-style: italic;">
                <strong>Red Flags:</strong> Patterns in residuals (like curves, increasing/decreasing trends, or clusters) 
                suggest your model is missing important relationships or violating key assumptions.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with concept_col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(74,144,226,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #1e3c72;">
            <h4 style="color: #1e3c72; margin-bottom: 1rem;">📏 The Least Squares Method: Finding the Best Fit</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>The Problem:</strong> When we have a scatter plot of data points, countless lines could be drawn 
                through them. But which line represents the "best" relationship? The least squares method solves this by 
                finding the line that minimizes the sum of squared differences between actual data points and predicted values.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>Why "Squared" Differences?</strong> We square the differences for three reasons: (1) it prevents 
                positive and negative errors from canceling out, (2) it gives more weight to larger errors, encouraging 
                the line to avoid big mistakes, and (3) it creates a smooth mathematical function that can be optimized.
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0; font-style: italic;">
                <strong>Business Analogy:</strong> Think of it like finding the fairest way to distribute resources. The least 
                squares method finds the line that makes the smallest total "complaints" (squared errors) from all data points.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255,87,34,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #ff5722;">
            <h4 style="color: #d84315; margin-bottom: 1rem;">📊 Model Evaluation: How Good is Good Enough?</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>R-Squared (R²):</strong> This tells you what percentage of variation in your outcome variable is 
                explained by your model. An R² of 0.80 means 80% of the variation in sales (for example) is explained by 
                your predictors, while 20% remains unexplained. Higher is generally better, but context matters.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                <strong>Mean Squared Error (MSE):</strong> This measures the average size of your prediction errors. Lower 
                MSE means more accurate predictions. It's especially useful for comparing different models on the same dataset.
            </p>
            <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0; font-style: italic;">
                <strong>Business Context Matters:</strong> A model with R² = 0.60 might be excellent for predicting customer 
                behavior (humans are unpredictable) but poor for predicting machine performance (should be more consistent).
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Advanced Concepts Section
    st.markdown("### 🎓 Advanced Concepts: Mastering Model Performance")
    
    advanced_col1, advanced_col2, advanced_col3 = st.columns(3)
    
    with advanced_col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(76,175,80,0.1) 0%, rgba(139,195,74,0.05) 100%); 
                    border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4caf50;">
            <h5 style="color: #2e7d32; margin-bottom: 0.8rem;">📈 Overfitting: Too Much of a Good Thing</h5>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                <strong>What It Is:</strong> Overfitting happens when your model learns the training data too well, including 
                all the random noise. It's like a student who memorizes practice problems but can't solve new ones.
            </p>
            <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                <strong>Business Impact:</strong> An overfitted model performs great on historical data but fails on new customers 
                or market conditions. It lacks generalizability - the key to practical business value.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with advanced_col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255,193,7,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                    border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #ffc107;">
            <h5 style="color: #e65100; margin-bottom: 0.8rem;">📉 Underfitting: Missing the Mark</h5>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                <strong>What It Is:</strong> Underfitting occurs when your model is too simple to capture the underlying 
                relationships in your data. It's like using a ruler to measure a curve - you'll miss important patterns.
            </p>
            <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                <strong>Business Impact:</strong> An underfitted model provides poor predictions and insights, leading to 
                missed opportunities and suboptimal business decisions.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with advanced_col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(3,169,244,0.1) 0%, rgba(33,150,243,0.05) 100%); 
                    border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #03a9f4;">
            <h5 style="color: #0277bd; margin-bottom: 0.8rem;">⚡ Heteroscedasticity: Unequal Variances</h5>
            <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0.8rem;">
                <strong>What It Is:</strong> This occurs when the spread of your residuals changes across different levels 
                of your predictor variables. For example, prediction errors might be larger for high-value customers than low-value ones.
            </p>
            <p style="font-size: 0.8rem; line-height: 1.3; margin-bottom: 0; font-style: italic;">
                <strong>Why It Matters:</strong> Heteroscedasticity can make your confidence intervals unreliable and affect 
                the validity of statistical tests in your model.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Bridge to Interactive Tools
    st.markdown("""
    ### 🚀 Ready to Apply These Concepts
    
    Now that you understand the fundamental concepts, let's put them into practice! The interactive tools below will help 
    you see these concepts in action, experiment with different scenarios, and build intuition for real-world applications.
    
    **Remember:** Every regression analysis should start with understanding these fundamentals. They guide your modeling 
    choices, help you interpret results, and ensure your conclusions are valid and actionable.
    """)

    # Comprehensive Regression Analysis Content
    st.markdown("---")
    st.markdown("### 🎮 Interactive Learning: Master Regression Analysis")

    # Enhanced tabs with comprehensive content
    tabs = st.tabs(["📈 Simple Linear", "📐 Multiple Regression", "🔍 Model Diagnostics", "🚀 Advanced Concepts"])  # Removed Business Applications tab

    with tabs[0]:
        st.markdown("#### 📈 Simple Linear Regression: Finding the Line")
    
        st.markdown("""
        **The Foundation of Predictive Modeling:**
    
        Simple linear regression finds the best straight line through your data points. 
        It's the gateway to understanding relationships between variables and making predictions.
        """)
    
        # Interactive regression demo
        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("**🎛️ Experiment Controls:**")
        
            # Data generation controls
            n_points = st.slider("Number of data points:", 20, 200, 50)
            true_slope = st.slider("True slope (relationship strength):", -3.0, 3.0, 2.0, 0.1)
            true_intercept = st.slider("True intercept (baseline):", -10.0, 10.0, 5.0, 0.5)
            noise_level = st.slider("Noise level (data scatter):", 0.1, 3.0, 0.5, 0.1)
        
            # Generate data
            np.random.seed(42)
            X = np.random.uniform(0, 10, n_points)
            y_true = true_slope * X + true_intercept
            y = y_true + np.random.normal(0, noise_level * 3, n_points)
        
            # Fit regression
            model = LinearRegression()
            X_reshape = X.reshape(-1, 1)
            model.fit(X_reshape, y)
            y_pred = model.predict(X_reshape)
            r2 = model.score(X_reshape, y)
        
            st.markdown("**📊 Model Results:**")
            col1a, col1b = st.columns(2)
            with col1a:
                st.metric("True Slope", f"{true_slope:.2f}")
                st.metric("Fitted Slope", f"{model.coef_[0]:.2f}")
            with col1b:
                st.metric("True Intercept", f"{true_intercept:.2f}")
                st.metric("Fitted Intercept", f"{model.intercept_:.2f}")
        
            st.metric("R² Score", f"{r2:.3f}")
    
        with col2:
            # Create scatter plot with regression line
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=X, y=y, mode='markers', name='Observed Data',
                                    marker=dict(color='#4a90e2', size=8, opacity=0.7)))
            fig.add_trace(go.Scatter(x=X, y=y_true, mode='lines', name='True Relationship',
                                    line=dict(color='green', width=2, dash='dash')))
            fig.add_trace(go.Scatter(x=X, y=y_pred, mode='lines', name='Fitted Regression Line',
                                    line=dict(color='red', width=3)))
            fig.update_layout(
                title=f"Linear Regression: Y = {true_slope}X + {true_intercept} + noise",
                xaxis_title="X (Independent Variable)",
                yaxis_title="Y (Dependent Variable)",
                height=400
            )
            st.plotly_chart(fig, use_container_width=True, key="simple_linear_regression")
    
        # Model interpretation
        slope_accuracy = abs(model.coef_[0] - true_slope)
        intercept_accuracy = abs(model.intercept_ - true_intercept)
    
        if r2 > 0.8:
            model_quality = "Excellent fit ✅"
        elif r2 > 0.6:
            model_quality = "Good fit 😊"
        elif r2 > 0.4:
            model_quality = "Moderate fit ⚠️"
        else:
            model_quality = "Poor fit ❌"
    
        st.info(f"""
        **📊 Model Interpretation:**
        - **Equation:** Y = {model.coef_[0]:.2f}X + {model.intercept_:.2f}
        - **R² = {r2:.3f}:** {r2*100:.1f}% of variance in Y is explained by X
        - **Model Quality:** {model_quality}
        - **Slope Error:** {slope_accuracy:.2f} (how close we got to true slope)
        - **Prediction:** For every 1-unit increase in X, Y increases by {model.coef_[0]:.2f} units
        """)
    
        # # Business example - COMMENTED OUT
        # st.markdown("---")
        # st.markdown("##### 💼 Business Example: Sales Forecasting")
    
        # business_example = st.selectbox("Choose business scenario:", 
        #                                ["Advertising Spend → Sales Revenue", "Experience → Salary", "Temperature → Ice Cream Sales"])
    
        # if business_example == "Advertising Spend → Sales Revenue":
        #     st.markdown("""
        #     **Scenario:** Predicting monthly sales revenue based on advertising spend
        
        #     - **X (Independent):** Monthly advertising spend ($1000s)
        #     - **Y (Dependent):** Monthly sales revenue ($1000s)
        #     - **Business Question:** How much should we spend on advertising to hit our revenue target?
        #     """)
        
        #     # Example calculation
        #     ad_spend = st.slider("Advertising spend ($1000s):", 0, 50, 20)
        #     predicted_revenue = model.coef_[0] * ad_spend + model.intercept_
        
        #     st.success(f"""
        #     **💰 Business Prediction:**
        #     - **Ad Spend:** ${ad_spend:,},000
        #     - **Predicted Revenue:** ${predicted_revenue*10:,.0f} (scaled for realism)
        #     - **ROI:** {(predicted_revenue*10)/(ad_spend*1000):.1f}x return on ad spend
        #     """)

    with tabs[1]:
        st.markdown("#### 📐 Multiple Regression: Beyond Simple Relationships")
    
        st.markdown("""
        **Real World Complexity:**
    
        Business outcomes usually depend on multiple factors. Multiple regression lets you model 
        these complex relationships and understand each factor's unique contribution.
        """)
    
        # Multiple regression demonstration
        st.markdown("##### 🎯 Multiple Regression Simulator")
    
        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("**📋 Model Configuration:**")
        
            # Configure multiple predictors
            include_x1 = st.checkbox("Include X1 (e.g., Advertising)", value=True)
            x1_effect = st.slider("X1 effect strength:", -2.0, 2.0, 1.5, 0.1) if include_x1 else 0
        
            include_x2 = st.checkbox("Include X2 (e.g., Seasonality)", value=True)
            x2_effect = st.slider("X2 effect strength:", -2.0, 2.0, 0.8, 0.1) if include_x2 else 0
        
            include_x3 = st.checkbox("Include X3 (e.g., Competition)", value=False)
            x3_effect = st.slider("X3 effect strength:", -2.0, 2.0, -0.3, 0.1) if include_x3 else 0
        
            base_value = st.slider("Baseline value:", 0, 50, 20)
            noise_multi = st.slider("Model noise:", 0.1, 2.0, 0.5, 0.1)
        
            # Generate multiple regression data
            np.random.seed(42)
            n_obs = 100
            X1 = np.random.uniform(0, 10, n_obs)
            X2 = np.random.uniform(0, 10, n_obs)
            X3 = np.random.uniform(0, 10, n_obs)
        
            y_multi = (base_value + 
                      (x1_effect * X1 if include_x1 else 0) +
                      (x2_effect * X2 if include_x2 else 0) +
                      (x3_effect * X3 if include_x3 else 0) +
                      np.random.normal(0, noise_multi * 5, n_obs))
        
            # Prepare data for sklearn
            X_multi = []
            feature_names = []
        
            if include_x1:
                X_multi.append(X1)
                feature_names.append("X1 (Advertising)")
            if include_x2:
                X_multi.append(X2)
                feature_names.append("X2 (Seasonality)")
            if include_x3:
                X_multi.append(X3)
                feature_names.append("X3 (Competition)")
        
            if X_multi:  # Only if at least one predictor is selected
                X_matrix = np.column_stack(X_multi)
            
                # Fit multiple regression
                multi_model = LinearRegression()
                multi_model.fit(X_matrix, y_multi)
                y_multi_pred = multi_model.predict(X_matrix)
                r2_multi = multi_model.score(X_matrix, y_multi)
            
                with col2:
                    st.markdown("**📊 Multiple Regression Results:**")
                
                    # Display coefficients
                    st.write("**Regression Equation:**")
                    equation = f"Y = {multi_model.intercept_:.2f}"
                    for i, (name, coef) in enumerate(zip(feature_names, multi_model.coef_)):
                        equation += f" + {coef:.2f}*{name.split()[0]}"
                    st.code(equation)
                
                    # Coefficient interpretation
                    st.write("**Coefficient Interpretation:**")
                    for name, coef, true_effect in zip(feature_names, multi_model.coef_, 
                                                      [x1_effect, x2_effect, x3_effect][:len(feature_names)]):
                        accuracy = abs(coef - true_effect)
                        st.write(f"- **{name}:** {coef:.2f} (True: {true_effect:.2f}, Error: {accuracy:.2f})")
                
                    st.metric("Multiple R²", f"{r2_multi:.3f}")
                
                    # Residuals vs fitted plot
                    residuals = y_multi - y_multi_pred
                    fig_resid = go.Figure()
                    fig_resid.add_trace(go.Scatter(x=y_multi_pred, y=residuals, mode='markers',
                                                 marker=dict(color='#4a90e2', size=6)))
                    fig_resid.add_hline(y=0, line_dash="dash", line_color="red")
                    fig_resid.update_layout(
                        title="Residuals vs Fitted Values",
                        xaxis_title="Fitted Values",
                        yaxis_title="Residuals",
                        height=300
                    )
                    st.plotly_chart(fig_resid, use_container_width=True, key="multiple_regression_residuals")
        
            else:
                with col2:
                    st.warning("Please select at least one predictor variable.")
    
        # Feature selection guidance
        st.markdown("---")
        st.markdown("##### 🎯 Feature Selection Best Practices")
    
        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("""
            **✅ Include Variables When:**
            - Strong theoretical relationship to outcome
            - Statistically significant coefficients
            - Improves model predictive accuracy
            - Business intuition supports inclusion
            """)
    
        with col2:
            st.markdown("""
            **❌ Exclude Variables When:**
            - Highly correlated with other predictors (multicollinearity)
            - Not statistically significant
            - Doesn't improve model performance
            - Overly complex without clear benefit
            """)

    with tabs[2]:
        st.markdown("#### 🔍 Model Diagnostics: Is Your Model Trustworthy?")
    
        st.markdown("""
        **Beyond R²: Model Validation**
    
        A high R² doesn't guarantee a good model. Diagnostic checks help you identify problems 
        and ensure your model's predictions are reliable.
        """)
        
        # Comprehensive explanation section
        st.markdown("---")
        st.markdown("### 📚 Understanding Model Diagnostics: A Complete Guide")
        
        # Introduction to diagnostics
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                    border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #4a90e2;">
            <h4 style="color: #2a5298; margin-bottom: 1rem;">🎯 Why Model Diagnostics Matter</h4>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                Imagine you're a doctor examining a patient. You wouldn't just check their temperature and declare them healthy - 
                you'd run multiple tests to ensure everything is working properly. Model diagnostics work the same way. They're 
                a comprehensive health check for your regression model, examining different aspects to ensure your predictions 
                are trustworthy and your conclusions are valid.
            </p>
            <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 0;">
                <strong>The Key Question:</strong> Just because a model seems to fit the data well (high R²), does that mean 
                it will make good predictions? Not necessarily! Diagnostics help us uncover hidden problems that could make 
                our model unreliable or misleading.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # The four key diagnostic plots explained
        st.markdown("### 🔬 The Four Essential Diagnostic Checks")
        
        diag_col1, diag_col2 = st.columns(2)
        
        with diag_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(76,175,80,0.1) 0%, rgba(139,195,74,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4caf50;">
                <h5 style="color: #2e7d32; margin-bottom: 0.8rem;">1️⃣ Residuals vs Fitted Values Plot</h5>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>What It Shows:</strong> This plot shows your prediction errors (residuals) against your predicted values. 
                    Think of it as checking whether your model makes consistent mistakes across all prediction levels.
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>What to Look For:</strong> The points should look like a random cloud around the horizontal zero line, 
                    like stars scattered randomly in the night sky. No patterns, no curves, no funnel shapes.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                    <strong>Red Flag:</strong> If you see a pattern (like a curve or a funnel), it means your model is systematically 
                    wrong in certain areas - like a scale that always adds 5 pounds for heavy objects but is accurate for light ones.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(255,193,7,0.1) 0%, rgba(255,152,0,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #ffc107;">
                <h5 style="color: #e65100; margin-bottom: 0.8rem;">2️⃣ Normal Q-Q Plot</h5>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>What It Shows:</strong> This checks if your residuals follow a normal distribution (bell curve). 
                    It's like checking if your errors are "normally" distributed - most small, few large, and symmetric.
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>What to Look For:</strong> Points should roughly follow the diagonal red line, especially in the middle. 
                    Some deviation at the ends is okay - like how most people are average height, with few very tall or short.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                    <strong>Why It Matters:</strong> Many statistical tests assume normal errors. If this assumption is violated, 
                    your confidence intervals and p-values might be wrong - like using the wrong formula to calculate interest.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with diag_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(3,169,244,0.1) 0%, rgba(33,150,243,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #03a9f4;">
                <h5 style="color: #0277bd; margin-bottom: 0.8rem;">3️⃣ Scale-Location Plot</h5>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>What It Shows:</strong> This checks if the spread of residuals is consistent across all prediction levels 
                    (homoscedasticity). It's testing whether your model is equally accurate for all predictions.
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>What to Look For:</strong> Points should be randomly scattered with no clear trend. The spread should 
                    stay roughly the same from left to right - like a consistent margin of error regardless of what you're measuring.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                    <strong>Real-World Example:</strong> If predicting house prices, your model shouldn't be more accurate for 
                    cheap houses than expensive ones. The error percentage should be consistent.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(156,39,176,0.1) 0%, rgba(124,77,255,0.05) 100%); 
                        border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #9c27b0;">
                <h5 style="color: #6a1b9a; margin-bottom: 0.8rem;">4️⃣ Key Metrics Explained</h5>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>R² (R-Squared):</strong> Percentage of variation explained. Like a test score - 0.80 means your model 
                    explains 80% of what's happening, missing 20%.
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>MSE (Mean Squared Error):</strong> Average squared prediction error. Lower is better - it's like your 
                    average mistake size, with bigger mistakes penalized more heavily.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                    <strong>MAE (Mean Absolute Error):</strong> Average absolute prediction error. Easier to interpret than MSE - 
                    if MAE = 5, your predictions are off by 5 units on average.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Common problems and solutions
        st.markdown("### ⚠️ Common Problems and How to Fix Them")
        
        problem_col1, problem_col2, problem_col3 = st.columns(3)
        
        with problem_col1:
            st.markdown("""
            <div style="background: rgba(255,87,34,0.1); border-radius: 10px; padding: 1rem; border-left: 3px solid #ff5722;">
                <h6 style="color: #d84315;">🔴 Non-Linear Pattern in Residuals</h6>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Problem:</strong> Your linear model is trying to fit a curved relationship.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Solution:</strong> Add polynomial terms or transform variables (log, square root).
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with problem_col2:
            st.markdown("""
            <div style="background: rgba(255,152,0,0.1); border-radius: 10px; padding: 1rem; border-left: 3px solid #ff9800;">
                <h6 style="color: #e65100;">🟡 Funnel Shape (Heteroscedasticity)</h6>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Problem:</strong> Predictions are less accurate for larger values.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Solution:</strong> Transform the dependent variable (often log transformation helps).
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with problem_col3:
            st.markdown("""
            <div style="background: rgba(76,175,80,0.1); border-radius: 10px; padding: 1rem; border-left: 3px solid #4caf50;">
                <h6 style="color: #2e7d32;">🟢 Non-Normal Residuals</h6>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Problem:</strong> Statistical tests may be invalid.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Solution:</strong> Check for outliers, consider robust regression methods.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
    
        # Use the multiple regression data from previous tab if available
        if 'multi_model' in locals() and X_multi:
            st.markdown("##### 🔬 Diagnostic Dashboard")
        
            # Create comprehensive diagnostics
            residuals = y_multi - y_multi_pred
            standardized_residuals = residuals / np.std(residuals)
        
            col1, col2 = st.columns(2)
        
            with col1:
                # 1. Residuals vs Fitted (already created above)
                st.markdown("**1. Residuals vs Fitted Values**")
                st.plotly_chart(fig_resid, use_container_width=True, key="diagnostics_residuals")
            
                if np.std(residuals) < 2.0:
                    st.success("✅ **Good:** Residuals show random pattern around zero")
                else:
                    st.warning("⚠️ **Check:** Residuals may show patterns - investigate")
        
            with col2:
                # 2. Q-Q plot for normality
                st.markdown("**2. Normal Q-Q Plot (Residuals)**")
            
                # Create Q-Q plot data
                from scipy.stats import probplot
                qq_data = probplot(residuals, dist="norm")
            
                fig_qq = go.Figure()
                fig_qq.add_trace(go.Scatter(x=qq_data[0][0], y=qq_data[0][1], mode='markers',
                                           name='Sample Quantiles', marker=dict(color='#4a90e2')))
                # Add theoretical line
                fig_qq.add_trace(go.Scatter(x=qq_data[0][0], y=qq_data[1][1] + qq_data[1][0] * qq_data[0][0],
                                           mode='lines', name='Theoretical Normal', line=dict(color='red')))
                fig_qq.update_layout(
                    title="Q-Q Plot: Testing Normality of Residuals",
                    xaxis_title="Theoretical Quantiles",
                    yaxis_title="Sample Quantiles",
                    height=300
                )
                st.plotly_chart(fig_qq, use_container_width=True, key="diagnostics_qq_plot")
            
                # Normality test
                from scipy.stats import shapiro
                shapiro_stat, shapiro_p = shapiro(residuals[:50] if len(residuals) > 50 else residuals)  # Limit for shapiro test
            
                if shapiro_p > 0.05:
                    st.success("✅ **Good:** Residuals appear normally distributed")
                else:
                    st.warning("⚠️ **Check:** Residuals may not be normal - consider transformations")
            
            # Add interpretation guide
            st.markdown("""
            <div style="background: rgba(74,144,226,0.1); border-radius: 10px; padding: 1rem; margin-top: 1rem;">
                <h6 style="color: #2a5298;">📖 How to Read These Plots</h6>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Residuals Plot (Left):</strong> Look for randomness. If you see a U-shape, your model is missing a curved relationship. 
                    If you see a cone shape (getting wider), your predictions become less accurate for larger values.
                </p>
                <p style="font-size: 0.85rem; line-height: 1.4;">
                    <strong>Q-Q Plot (Right):</strong> Points should follow the red line. S-shaped curves suggest heavy tails (more extreme values than expected). 
                    Deviations at ends are less concerning than in the middle.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
            # Additional diagnostics
            st.markdown("---")
            col3, col4 = st.columns(2)
        
            with col3:
                # 3. Scale-Location plot
                st.markdown("**3. Scale-Location Plot**")
            
                fitted_vals = y_multi_pred
                sqrt_abs_resid = np.sqrt(np.abs(standardized_residuals))
            
                fig_scale = go.Figure()
                fig_scale.add_trace(go.Scatter(x=fitted_vals, y=sqrt_abs_resid, mode='markers',
                                             marker=dict(color='#4a90e2', size=6)))
                fig_scale.update_layout(
                    title="Scale-Location: Checking Homoscedasticity",
                    xaxis_title="Fitted Values",
                    yaxis_title="√|Standardized Residuals|",
                    height=300
                )
                st.plotly_chart(fig_scale, use_container_width=True, key="diagnostics_scale_location")
        
            with col4:
                # 4. Leverage vs Residuals
                st.markdown("**4. Model Summary Statistics**")
            
                # Calculate key metrics
                mse = np.mean(residuals**2)
                mae = np.mean(np.abs(residuals))
            
                st.metric("R² (Explained Variance)", f"{r2_multi:.3f}")
                st.metric("Mean Squared Error", f"{mse:.2f}")
                st.metric("Mean Absolute Error", f"{mae:.2f}")
                st.metric("Residual Standard Error", f"{np.std(residuals):.2f}")
            
                # Model assumptions check
                assumptions_score = 0
                if shapiro_p > 0.05: assumptions_score += 1
                if np.std(residuals) < 2.0: assumptions_score += 1
                if r2_multi > 0.5: assumptions_score += 1
            
                if assumptions_score >= 2:
                    st.success(f"✅ **Model Quality:** Good ({assumptions_score}/3 checks passed)")
                else:
                    st.warning(f"⚠️ **Model Quality:** Needs improvement ({assumptions_score}/3 checks passed)")
            
            # Comprehensive interpretation summary
            st.markdown("---")
            st.markdown("### 🎓 Putting It All Together: What Do These Diagnostics Tell You?")
            
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                        border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">📊 Your Model Report Card</h4>
                <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                    Think of these diagnostics as a comprehensive report card for your regression model. Just like a student needs 
                    good grades in multiple subjects to succeed, your model needs to pass multiple diagnostic checks to be trustworthy.
                </p>
                <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                    <strong>The Bottom Line:</strong> A model with high R² but failed diagnostics is like a car with a powerful engine 
                    but faulty brakes - it might seem impressive, but you shouldn't trust it for important decisions.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            # Action steps based on diagnostics
            col_action1, col_action2 = st.columns(2)
            
            with col_action1:
                st.markdown("""
                <div style="background: rgba(76,175,80,0.1); border-radius: 10px; padding: 1rem;">
                    <h5 style="color: #2e7d32;">✅ When Your Model Passes All Checks</h5>
                    <ul style="font-size: 0.85rem; line-height: 1.4;">
                        <li>Your predictions are reliable</li>
                        <li>Confidence intervals are trustworthy</li>
                        <li>You can make business decisions based on the model</li>
                        <li>Statistical tests (p-values) are valid</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            with col_action2:
                st.markdown("""
                <div style="background: rgba(255,152,0,0.1); border-radius: 10px; padding: 1rem;">
                    <h5 style="color: #e65100;">⚠️ When Diagnostics Show Problems</h5>
                    <ul style="font-size: 0.85rem; line-height: 1.4;">
                        <li>Don't panic - most models need refinement</li>
                        <li>Try transforming variables (log, square root)</li>
                        <li>Consider adding or removing predictors</li>
                        <li>Look for outliers that might be skewing results</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            # Final wisdom
            st.info("""
            💡 **Remember:** Perfect diagnostics are rare in real-world data. The goal is to understand your model's limitations 
            and ensure it's good enough for your specific needs. A model with minor diagnostic issues might still be valuable 
            if you understand and account for its weaknesses.
            """)
    
        else:
            st.info("💡 **Note:** Run the Multiple Regression tab first to generate model diagnostics.")
            
            # Still provide educational content even without data
            st.markdown("### 📚 Learn About Diagnostics While You Wait")
            
            st.markdown("""
            <div style="background: rgba(74,144,226,0.1); border-radius: 15px; padding: 1.5rem;">
                <h4 style="color: #2a5298;">🤔 Quick Diagnostic Quiz</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 1rem;">
                    <strong>Question:</strong> Why might a model with R² = 0.95 still be unreliable?
                </p>
                <details>
                    <summary style="cursor: pointer; color: #4a90e2; font-weight: bold;">Click for Answer</summary>
                    <p style="font-size: 0.9rem; line-height: 1.5; margin-top: 0.5rem;">
                        A high R² only tells you the model fits the training data well. It doesn't guarantee:
                        <ul>
                            <li>The model will work on new data (overfitting)</li>
                            <li>The assumptions are met (normality, homoscedasticity)</li>
                            <li>There are no influential outliers distorting results</li>
                            <li>The relationship is actually linear</li>
                        </ul>
                        This is why diagnostics are essential - they reveal problems that R² alone can't detect!
                    </p>
                </details>
            </div>
            """, unsafe_allow_html=True)

    with tabs[3]:
        st.markdown("#### 🚀 Advanced Concepts: Beyond Linear Relationships")
    
        st.markdown("""
        **Expanding Your Modeling Toolkit:**
    
        Linear regression is just the beginning. Advanced techniques help you handle 
        non-linear relationships, prevent overfitting, and bridge to machine learning.
        """)
    
        # Advanced topic selector
        advanced_topic = st.selectbox("Choose advanced topic to explore:", 
                                     ["Polynomial Regression", "Regularization (Ridge/Lasso)", "Logistic Regression Preview"])
    
        if advanced_topic == "Polynomial Regression":
            st.markdown("##### 📊 Polynomial Regression: Capturing Curves")
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**When Linear Isn't Enough:**")
                st.markdown("Sometimes relationships are curved, not straight. Polynomial regression adds flexibility.")
            
                # Polynomial degree selector
                poly_degree = st.slider("Polynomial degree:", 1, 6, 2)
                n_poly_points = st.slider("Number of data points:", 30, 150, 80)
                poly_noise = st.slider("Noise level:", 0.1, 2.0, 0.8)
            
                # Generate polynomial data
                np.random.seed(42)
                X_poly = np.linspace(0, 4, n_poly_points)
                y_true_poly = 2 * X_poly**2 - 3 * X_poly + 1  # True quadratic relationship
                y_poly = y_true_poly + np.random.normal(0, poly_noise * 2, n_poly_points)
            
                # Fit polynomial
                from sklearn.preprocessing import PolynomialFeatures
                poly_features = PolynomialFeatures(degree=poly_degree)
                X_poly_features = poly_features.fit_transform(X_poly.reshape(-1, 1))
            
                poly_model = LinearRegression()
                poly_model.fit(X_poly_features, y_poly)
            
                # Generate smooth curve for plotting
                X_smooth = np.linspace(0, 4, 200)
                X_smooth_features = poly_features.transform(X_smooth.reshape(-1, 1))
                y_smooth_pred = poly_model.predict(X_smooth_features)
            
                r2_poly = poly_model.score(X_poly_features, y_poly)
            
                st.metric("Polynomial R²", f"{r2_poly:.3f}")
                st.metric("Model Complexity", f"Degree {poly_degree}")
        
            with col2:
                # Plot polynomial fit
                fig_poly = go.Figure()
                fig_poly.add_trace(go.Scatter(x=X_poly, y=y_poly, mode='markers', name='Data',
                                             marker=dict(color='#4a90e2', size=6)))
                fig_poly.add_trace(go.Scatter(x=X_poly, y=y_true_poly, mode='lines', name='True Curve',
                                             line=dict(color='green', width=2, dash='dash')))
                fig_poly.add_trace(go.Scatter(x=X_smooth, y=y_smooth_pred, mode='lines', 
                                             name=f'Degree {poly_degree} Fit',
                                             line=dict(color='red', width=3)))
                fig_poly.update_layout(
                    title="Polynomial Regression: Capturing Non-Linear Relationships",
                    xaxis_title="X",
                    yaxis_title="Y",
                    height=400
                )
                st.plotly_chart(fig_poly, use_container_width=True, key="polynomial_regression")
        
            # Overfitting warning
            if poly_degree >= 4:
                st.warning("⚠️ **Overfitting Risk:** High-degree polynomials may memorize noise rather than learn patterns. Consider cross-validation.")
            elif r2_poly > 0.95:
                st.success("✅ **Excellent Fit:** Model captures the underlying pattern well.")
    
        elif advanced_topic == "Regularization (Ridge/Lasso)":
            st.markdown("##### 🎯 Regularization: Preventing Overfitting")
            
            # Introduction with simple analogy
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); 
                        border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem; border-left: 5px solid #4a90e2;">
                <h4 style="color: #2a5298; margin-bottom: 1rem;">🏋️ The Problem: When Models Try Too Hard</h4>
                <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 1rem;">
                    Imagine you're studying for an exam. You could memorize every single detail from your textbook, including 
                    page numbers and typos. But on the actual exam with new questions, you'd struggle because you memorized 
                    instead of understanding. This is <strong>overfitting</strong> - your model learns the training data too 
                    perfectly, including all its quirks and noise.
                </p>
                <p style="font-size: 0.95rem; line-height: 1.6; margin-bottom: 0;">
                    <strong>Regularization is like a wise teacher</strong> who says: "Don't memorize everything - focus on the 
                    important patterns. Keep your answers simple unless complexity is truly needed." It prevents your model from 
                    becoming too complex by adding a penalty for large coefficients.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            # Ridge vs Lasso explanation
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(76,175,80,0.1) 0%, rgba(139,195,74,0.05) 100%); 
                            border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #4caf50;">
                    <h5 style="color: #2e7d32; margin-bottom: 0.8rem;">🏔️ Ridge Regression (L2)</h5>
                    <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                        <strong>The Gentle Approach:</strong> Ridge regression is like a parent who wants all their children 
                        (features) to contribute but keeps them all well-behaved. It shrinks all coefficients proportionally 
                        but never to exactly zero.
                    </p>
                    <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                        <strong>How it Works:</strong> Adds the sum of squared coefficients to the loss function. Large coefficients 
                        get penalized more, forcing the model to spread importance across features.
                    </p>
                    <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                        <strong>Best for:</strong> When you believe all features are somewhat relevant and want to keep them all 
                        but control their influence.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(255,152,0,0.1) 0%, rgba(255,193,7,0.05) 100%); 
                            border-radius: 12px; padding: 1.3rem; margin-bottom: 1rem; border-left: 4px solid #ff9800;">
                    <h5 style="color: #e65100; margin-bottom: 0.8rem;">📌 Lasso Regression (L1)</h5>
                    <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                        <strong>The Selective Approach:</strong> Lasso is like a strict editor who cuts unnecessary words from 
                        an article. It can completely eliminate features by setting their coefficients to exactly zero.
                    </p>
                    <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                        <strong>How it Works:</strong> Adds the sum of absolute values of coefficients to the loss function. 
                        This creates "sharp corners" that push some coefficients to exactly zero.
                    </p>
                    <p style="font-size: 0.85rem; line-height: 1.4; margin-bottom: 0; font-style: italic;">
                        <strong>Best for:</strong> When you suspect only a few features are truly important and want automatic 
                        feature selection.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            # Interactive demonstration
            st.markdown("---")
            st.markdown("### 🎮 Interactive Regularization Demo")
            
            demo_col1, demo_col2 = st.columns(2)
            
            with demo_col1:
                st.markdown("**🎛️ Control Panel:**")
                
                # Regularization controls
                reg_type = st.radio("Regularization Type:", ["None", "Ridge (L2)", "Lasso (L1)"])
                if reg_type != "None":
                    alpha = st.slider("Regularization Strength (α):", 0.01, 10.0, 1.0, 0.1)
                else:
                    alpha = 0
                
                n_features = st.slider("Number of features:", 5, 20, 10)
                n_samples = st.slider("Number of samples:", 50, 200, 100)
                noise_level = st.slider("Noise level:", 0.1, 2.0, 0.5)
                
                # Generate synthetic data with some irrelevant features
                np.random.seed(42)
                X_reg = np.random.randn(n_samples, n_features)
                
                # Only first 3 features are truly relevant
                true_coefs = np.zeros(n_features)
                true_coefs[0] = 3.0
                true_coefs[1] = -2.0
                true_coefs[2] = 1.5
                
                y_reg = X_reg @ true_coefs + np.random.normal(0, noise_level, n_samples)
                
                # Fit models
                from sklearn.linear_model import Ridge, Lasso
                
                if reg_type == "None":
                    model_reg = LinearRegression()
                elif reg_type == "Ridge (L2)":
                    model_reg = Ridge(alpha=alpha)
                else:  # Lasso
                    model_reg = Lasso(alpha=alpha, max_iter=2000)
                
                model_reg.fit(X_reg, y_reg)
                coefs = model_reg.coef_
                
                # Display coefficients
                st.markdown("**📊 Coefficient Values:**")
                
                # Show first few coefficients
                for i in range(min(5, n_features)):
                    true_val = true_coefs[i]
                    fitted_val = coefs[i]
                    
                    if abs(fitted_val) < 0.01:
                        color = "🔴"  # Zero or near-zero
                    elif abs(fitted_val - true_val) < 0.5:
                        color = "🟢"  # Close to true value
                    else:
                        color = "🟡"  # Different from true value
                    
                    st.write(f"{color} Feature {i+1}: True={true_val:.1f}, Fitted={fitted_val:.2f}")
                
                # Count non-zero coefficients
                non_zero = np.sum(np.abs(coefs) > 0.01)
                st.metric("Non-zero coefficients:", f"{non_zero}/{n_features}")
                
                # Model performance
                r2_reg = model_reg.score(X_reg, y_reg)
                st.metric("Training R²:", f"{r2_reg:.3f}")
            
            with demo_col2:
                # Visualize coefficients
                fig_coef = go.Figure()
                
                # True coefficients
                fig_coef.add_trace(go.Bar(
                    x=[f"F{i+1}" for i in range(n_features)],
                    y=true_coefs,
                    name="True Coefficients",
                    marker_color='green',
                    opacity=0.6
                ))
                
                # Fitted coefficients
                fig_coef.add_trace(go.Bar(
                    x=[f"F{i+1}" for i in range(n_features)],
                    y=coefs,
                    name=f"{reg_type} Coefficients",
                    marker_color='#4a90e2'
                ))
                
                fig_coef.update_layout(
                    title=f"Coefficient Comparison: {reg_type}",
                    xaxis_title="Features",
                    yaxis_title="Coefficient Value",
                    barmode='group',
                    height=400,
                    showlegend=True
                )
                st.plotly_chart(fig_coef, use_container_width=True, key="regularization_coefficients")
                
                # Interpretation
                if reg_type == "Ridge (L2)":
                    st.info("""
                    **📊 Ridge Behavior:** Notice how Ridge shrinks all coefficients but keeps them non-zero. 
                    Even irrelevant features (4+) retain small values. Higher α means more shrinkage.
                    """)
                elif reg_type == "Lasso (L1)":
                    st.success("""
                    **✂️ Lasso Behavior:** See how Lasso sets many coefficients to exactly zero, effectively 
                    selecting only important features. This automatic feature selection is Lasso's superpower!
                    """)
                else:
                    st.warning("""
                    **⚠️ No Regularization:** Without regularization, the model may overfit, especially with 
                    many features and limited data. Irrelevant features get random coefficients.
                    """)
            
            # Practical guidance
            st.markdown("---")
            st.markdown("### 📚 When to Use Which?")
            
            guide_col1, guide_col2, guide_col3 = st.columns(3)
            
            with guide_col1:
                st.markdown("""
                <div style="background: rgba(74,144,226,0.1); border-radius: 10px; padding: 1rem;">
                    <h6 style="color: #2a5298;">🎯 Use Regular Regression When:</h6>
                    <ul style="font-size: 0.85rem; line-height: 1.4;">
                        <li>You have lots of data relative to features</li>
                        <li>Features are carefully selected</li>
                        <li>Overfitting isn't a concern</li>
                        <li>You need interpretable coefficients</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            with guide_col2:
                st.markdown("""
                <div style="background: rgba(76,175,80,0.1); border-radius: 10px; padding: 1rem;">
                    <h6 style="color: #2e7d32;">🏔️ Use Ridge When:</h6>
                    <ul style="font-size: 0.85rem; line-height: 1.4;">
                        <li>You have multicollinearity</li>
                        <li>All features are somewhat relevant</li>
                        <li>You want stable predictions</li>
                        <li>Dataset is small or noisy</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            with guide_col3:
                st.markdown("""
                <div style="background: rgba(255,152,0,0.1); border-radius: 10px; padding: 1rem;">
                    <h6 style="color: #e65100;">📌 Use Lasso When:</h6>
                    <ul style="font-size: 0.85rem; line-height: 1.4;">
                        <li>You suspect few features matter</li>
                        <li>You want automatic feature selection</li>
                        <li>Model simplicity is important</li>
                        <li>You have many irrelevant features</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            # Real-world example
            st.markdown("---")
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                        border-radius: 15px; padding: 1.5rem; margin-bottom: 1rem; border-left: 5px solid #1e3c72;">
                <h4 style="color: #1e3c72; margin-bottom: 1rem;">💼 Real-World Example: Predicting House Prices</h4>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    Imagine you have 100 features about houses: square footage, number of rooms, age, neighborhood characteristics, 
                    distance to schools, crime rates, weather patterns, and even the color of the front door.
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>Without Regularization:</strong> Your model might think the door color is important just because, 
                    by chance, red doors had higher prices in your training data. This is overfitting!
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0.8rem;">
                    <strong>With Ridge:</strong> The model would keep all 100 features but reduce their individual impacts, 
                    preventing any single feature from dominating just due to noise.
                </p>
                <p style="font-size: 0.9rem; line-height: 1.5; margin-bottom: 0;">
                    <strong>With Lasso:</strong> The model might keep only 15 truly important features (size, location, age) 
                    and completely ignore irrelevant ones like door color, giving you a simpler, more interpretable model.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.success("""
            💡 **Key Takeaway:** Regularization is your insurance policy against overfitting. It trades a small amount 
            of training accuracy for much better performance on new, unseen data. Think of it as teaching your model 
            to be street-smart, not just book-smart!
            """)
    
        elif advanced_topic == "Logistic Regression Preview":
            st.markdown("##### 🔄 Logistic Regression: Binary Outcomes")
        
            st.markdown("""
            **Beyond Continuous Outcomes:**
        
            Sometimes you want to predict yes/no, success/failure, or buy/don't buy. 
            Logistic regression extends linear regression to binary classification.
            """)
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**🎯 Business Examples:**")
                st.markdown("""
                - **Will customer churn?** (Yes/No)
                - **Will email be opened?** (Opened/Not Opened)
                - **Will loan default?** (Default/Repay)
                - **Will product sell?** (Sold/Not Sold)
                """)
            
                st.markdown("**Key Differences from Linear Regression:**")
                st.markdown("""
                - **Output:** Probability (0 to 1) instead of continuous value
                - **Curve:** S-shaped (sigmoid) instead of straight line
                - **Interpretation:** Odds ratios instead of linear coefficients
                """)
        
            with col2:
                # Simple logistic curve demonstration
                X_logistic = np.linspace(-6, 6, 100)
                y_logistic = 1 / (1 + np.exp(-X_logistic))
            
                fig_logistic = go.Figure()
                fig_logistic.add_trace(go.Scatter(x=X_logistic, y=y_logistic, mode='lines',
                                                 name='Sigmoid Function', line=dict(color='#4a90e2', width=3)))
                fig_logistic.add_hline(y=0.5, line_dash="dash", line_color="red", 
                                      annotation_text="Decision Boundary (50%)")
                fig_logistic.update_layout(
                    title="Logistic Regression: S-Shaped Probability Curve",
                    xaxis_title="X (Predictor Variable)",
                    yaxis_title="Probability of Success",
                    height=400
                )
                st.plotly_chart(fig_logistic, use_container_width=True, key="logistic_regression_sigmoid")
        
            st.info("💪 **Bridge to Machine Learning:** Logistic regression is your first step into classification algorithms. Master this, and you're ready for advanced ML techniques!")

    # # Business Applications tab - COMMENTED OUT
    # with tabs[4]:
    #     st.markdown("#### 💼 Business Applications: Regression in Action")
    
    #     st.markdown("""
    #     **Real-World Case Studies:**
    
    #     See how regression analysis solves actual business problems across different industries.
    #     """)
    
    #     # Business case selector
    #     case_study = st.selectbox("Choose a business case study:", 
    #                              ["E-commerce: Sales Forecasting", "Finance: Credit Risk Modeling", "Marketing: Customer Lifetime Value"])
    
    #     if case_study == "E-commerce: Sales Forecasting":
    #         st.markdown("##### 🛏️ E-commerce Sales Forecasting")
    #     
    #         st.markdown("""
    #         **Business Challenge:** 
    #         An online retailer needs to predict monthly sales to optimize inventory and marketing spend.
    #     
    #         **Available Data:**
    #         - Monthly advertising spend
    #         - Number of website visitors
    #         - Average order value
    #         - Seasonal factors
    #         - Competitor promotions
    #         """)
    #     
    #         # Simulate realistic e-commerce data
    #         np.random.seed(42)
    #         months = 24
    #     
    #         # Generate realistic predictors
    #         ad_spend = np.random.uniform(10, 50, months)  # $10k - $50k monthly ad spend
    #         visitors = ad_spend * 1000 + np.random.normal(0, 5000, months)  # Visitors correlate with ad spend
    #         avg_order_value = np.random.normal(75, 10, months)  # Average ~$75 per order
    #         seasonality = np.sin(np.arange(months) * 2 * np.pi / 12) * 10 + 10  # Seasonal effect
    #     
    #         # Sales model: realistic business relationship
    #         sales = (ad_spend * 2.5 +  # $2.50 sales per $1 ad spend
    #                 visitors * 0.002 +  # $2 sales per 1000 visitors  
    #                 avg_order_value * 0.8 +  # Strong correlation with order value
    #                 seasonality +  # Seasonal boost
    #                 np.random.normal(0, 10, months))  # Some randomness
    #     
    #         # Fit comprehensive model
    #         X_ecom = np.column_stack([ad_spend, visitors/1000, avg_order_value, seasonality])
    #         ecom_model = LinearRegression()
    #         ecom_model.fit(X_ecom, sales)
    #         sales_pred = ecom_model.predict(X_ecom)
    #         r2_ecom = ecom_model.score(X_ecom, sales)
    #     
    #         col1, col2 = st.columns(2)
    #     
    #         with col1:
    #             st.markdown("**📊 Model Results:**")
    #         
    #             feature_names_ecom = ["Ad Spend ($1k)", "Visitors (1000s)", "Avg Order Value", "Seasonality"]
    #             st.write("**Regression Equation:**")
    #             equation_ecom = f"Sales = {ecom_model.intercept_:.1f}"
    #             for name, coef in zip(feature_names_ecom, ecom_model.coef_):
    #                 equation_ecom += f" + {coef:.2f}*{name.split()[0]}"
    #             st.code(equation_ecom)
    #         
    #             st.metric("Model R²", f"{r2_ecom:.3f}")
    #         
    #             # Business interpretation
    #             st.markdown("**💰 Business Insights:**")
    #             st.write(f"- Each $1k in ad spend generates ${ecom_model.coef_[0]*1:.2f}k in additional sales")
    #             st.write(f"- Each 1000 visitors generate ${ecom_model.coef_[1]*1:.2f}k in sales")
    #             st.write(f"- $1 increase in avg order value adds ${ecom_model.coef_[2]*1:.2f}k monthly sales")
    #             st.write(f"- Seasonality impact: ±${abs(ecom_model.coef_[3]*10):.1f}k per month")
    #     
    #         with col2:
    #             # Prediction tool
    #             st.markdown("**🔮 Sales Prediction Tool:**")
    #         
    #             pred_ad_spend = st.slider("Planned ad spend ($1k):", 10, 60, 30)
    #             pred_visitors = st.slider("Expected visitors (1000s):", 20, 80, 40)
    #             pred_avg_order = st.slider("Target avg order value ($):", 60, 100, 75)
    #             pred_season = st.selectbox("Season:", 
    #                                      ["Peak (Holiday)", "High (Summer)", "Normal (Spring/Fall)", "Low (Winter)"])
    #         
    #             season_values = {"Peak (Holiday)": 20, "High (Summer)": 15, "Normal (Spring/Fall)": 10, "Low (Winter)": 5}
    #             pred_seasonality = season_values[pred_season]
    #         
    #             # Make prediction
    #             pred_input = np.array([[pred_ad_spend, pred_visitors, pred_avg_order, pred_seasonality]])
    #             predicted_sales = ecom_model.predict(pred_input)[0]
    #         
    #             st.metric("Predicted Monthly Sales", f"${predicted_sales:.0f}k")
    #         
    #             # ROI calculation
    #             roi = predicted_sales / pred_ad_spend
    #             st.metric("Advertising ROI", f"{roi:.1f}x")
    #         
    #             if roi > 3:
    #                 st.success("✅ **Excellent ROI** - Strong advertising efficiency")
    #             elif roi > 2:
    #                 st.info("😊 **Good ROI** - Profitable advertising")
    #             else:
    #                 st.warning("⚠️ **Low ROI** - Consider optimizing ad spend")
    #     
    #         # Time series plot
    #         months_labels = [f"Month {i+1}" for i in range(months)]
    #         fig_time = go.Figure()
    #         fig_time.add_trace(go.Scatter(x=months_labels, y=sales, mode='markers+lines', 
    #                                      name='Actual Sales', line=dict(color='#4a90e2')))
    #         fig_time.add_trace(go.Scatter(x=months_labels, y=sales_pred, mode='lines', 
    #                                      name='Predicted Sales', line=dict(color='red', dash='dash')))
    #         fig_time.update_layout(
    #             title="Sales Forecasting Model Performance",
    #             xaxis_title="Month",
    #             yaxis_title="Sales ($1000s)",
    #             height=400
    #         )
    #         st.plotly_chart(fig_time, use_container_width=True, key="business_case_time_series")
    #     
    #         st.success(f"""
    #         **🎯 Business Value:**
    #         - **Accuracy:** Model explains {r2_ecom*100:.1f}% of sales variance
    #         - **Planning:** Optimize ad spend allocation across seasons
    #         - **Budgeting:** Predict revenue for financial planning
    #         - **Inventory:** Align stock levels with forecasted demand
    #         """)

    # Key Takeaways
    st.markdown("---")
    st.markdown("##### 🎯 Key Takeaways from Regression Analysis")

    st.success("""
    **🧠 What You've Mastered:**

    1. **Simple Linear Regression:** Understanding relationships between two variables
    2. **Multiple Regression:** Modeling complex, multi-factor relationships
    3. **Model Diagnostics:** Validating assumptions and ensuring model reliability
    4. **Advanced Techniques:** Polynomial regression and logistic regression preview
    5. **Business Applications:** Real-world forecasting and decision-making

    **🔑 Core Insight:** Regression analysis transforms relationships in your data into predictive models, enabling data-driven forecasting and strategic decision-making.
    """)

    # Bridge to Machine Learning
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(42,82,152,0.05) 100%); 
                padding: 1rem; border-radius: 10px; margin-bottom: 1.5rem; border-left: 4px solid #4a90e2;">
        <h3>🚀 Bridge to Machine Learning: Your Gateway to AI</h3>
        <p><strong>Congratulations! You've completed the Statistics journey.</strong> From describing data to modeling complex relationships, you now have the foundation for advanced analytics.</p>
        <p><strong>What's Next: Machine Learning</strong></p>
        <ul>
            <li><strong>Supervised Learning:</strong> Your regression skills extend to classification, decision trees, and neural networks</li>
            <li><strong>Feature Engineering:</strong> Your understanding of variable relationships guides feature selection</li>
            <li><strong>Model Validation:</strong> Your diagnostic skills scale to cross-validation and performance metrics</li>
            <li><strong>Business Impact:</strong> Your statistical thinking ensures ML models solve real business problems</li>
        </ul>
        <p><strong>🌊 You've successfully navigated the waters of uncertainty and are ready to explore the AI frontier!</strong></p>
    </div>
    """, unsafe_allow_html=True)

    # Bridge to ML
    st.markdown("---")
    st.markdown("### 🚀 Bridge to Machine Learning")

    st.markdown("""
    **How Regression Leads to ML:**

    - **Linear Regression** → Neural Networks (single neuron)
    - **Logistic Regression** → Classification algorithms
    - **Polynomial Regression** → Non-linear models
    - **Regularization** → Preventing overfitting in ML
    - **Model Evaluation** → Cross-validation and ML metrics
    """)


    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; color: #4a90e2;">
        <p>Part of the Statistics: Navigating Uncertainty Series</p>
    </div>
    """, unsafe_allow_html=True)