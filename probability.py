import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from scipy.special import erf
from scipy.stats import norm

def show_probability_page():
    """
    Display the Probability Basics page content.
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
        <h1>🎲 Probability Basics</h1>
        <p>Understanding and Quantifying Uncertainty</p>
    </div>
    """, unsafe_allow_html=True)

    # Navigation handled by main app

    st.markdown("---")

    # Main content
    st.markdown("## 🎯 Module Overview")

    st.info("""
    **Welcome to Probability Basics!**

    This module will teach you how to:
    - Understand fundamental probability concepts
    - Apply Bayes' theorem to update beliefs
    - Work with probability distributions
    - Model uncertainty in business decisions
    """)

    # Core Topics
    st.markdown("### 📚 Core Topics")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **1. Fundamental Concepts**
        - Sample space and events
        - Probability rules (addition, multiplication)
        - Conditional probability
    
        **2. Bayes' Theorem**
        - Formula and intuition
        - Updating beliefs with evidence
        - False positives/negatives
        """)

    with col2:
        st.markdown("""
        **3. Random Variables & Distributions**
        - Discrete vs continuous
        - Expected value and variance
        - Normal, Binomial, Poisson distributions
    
        **4. Business Applications**
        - Risk modeling
        - Quality control
        - Customer behavior prediction
        """)

    # Comprehensive Probability Education
    st.markdown("---")
    st.markdown("### 🎮 Interactive Learning: Explore Probability Concepts")

    # Add comprehensive probability content
    tabs = st.tabs(["🎯 Fundamentals", "🧮 Bayes' Theorem", "📊 Distributions", "🎮 Simulations", "💼 Applications"])

    with tabs[0]:
        st.markdown("#### 🎯 Probability Fundamentals")

        # Bridge from Descriptive Statistics
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); border-radius: 15px; padding: 1.2rem; margin: 0.8rem 0; border-left: 5px solid #4a90e2; backdrop-filter: blur(10px); box-shadow: 0 4px 16px rgba(0,0,0,0.1);">
            <h3 style="color: #4a90e2; font-size: 1.1rem; margin-bottom: 0.6rem;">🔗 From Descriptive Statistics to Probability</h3>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Descriptive Statistics Foundation:</strong> You've learned to analyze what happened in your data - means, medians, distributions, and patterns in historical information.</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Probability Bridge:</strong> Now we shift from "What happened?" to "What might happen?" Probability quantifies uncertainty and helps predict future outcomes based on patterns.</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Key Shift:</strong> From analyzing past data to modeling future possibilities and making decisions under uncertainty.</p>
        </div>
        """, unsafe_allow_html=True)
    
        st.markdown("##### 🌍 What is Probability? Understanding Uncertainty")
    
        st.markdown("""
        **The Big Question: How likely is something to happen?**
    
        Imagine you're planning a company picnic. Will it rain? Will customers like your new product? Will your investment grow? 
        Probability is the mathematical language we use to quantify uncertainty and make better decisions when we can't predict the future with certainty.
    
        **Think of probability as:** A way to put numbers on our uncertainty, ranging from "never happens" (0) to "always happens" (1).
        """)

        # Core concept explanation with examples
        st.markdown("##### 📊 The Foundation: Sample Space and Events")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 Sample Space</h4>
                <p><strong>What it is:</strong> All possible outcomes of an experiment or situation</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li><strong>Coin flip:</strong> {Heads, Tails}</li>
                    <li><strong>Dice roll:</strong> {1, 2, 3, 4, 5, 6}</li>
                    <li><strong>Customer response:</strong> {Buy, Don't Buy}</li>
                    <li><strong>Stock price tomorrow:</strong> {Up, Down, Same}</li>
                </ul>
                <p><strong>Key insight:</strong> You must identify ALL possibilities before calculating probabilities!</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 Events</h4>
                <p><strong>What it is:</strong> Specific outcomes or combinations of outcomes we're interested in</p>
                <p><strong>Examples:</strong></p>
                <ul>
                    <li><strong>Simple event:</strong> Rolling a 6</li>
                    <li><strong>Compound event:</strong> Rolling an even number {2, 4, 6}</li>
                    <li><strong>Business event:</strong> "Customer purchases within 30 days"</li>
                    <li><strong>Complex event:</strong> "High sales AND good weather"</li>
                </ul>
                <p><strong>Key insight:</strong> Events can be simple (one outcome) or complex (multiple outcomes)!</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("##### 🧮 The Three Golden Rules of Probability")
    
        st.markdown("**Understanding these rules is crucial for all probability calculations:**")

        # Rule 1
        st.markdown("**1️⃣ The Range Rule: Probabilities Live Between 0 and 1**")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">📏 The Scale</h4>
                <p><strong>0:</strong> Impossible (0% chance)</p>
                <ul><li>"Flipping a coin and getting both heads and tails"</li></ul>
                <p><strong>0.5:</strong> Equally likely (50% chance)</p>
                <ul><li>"Fair coin landing heads"</li></ul>
                <p><strong>1:</strong> Certain (100% chance)</p>
                <ul><li>"Sun rising tomorrow"</li></ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **💼 Business Examples:**
            - P(Customer complaint) = 0.03 (3% of customers complain)
            - P(Email opened) = 0.25 (25% open rate)
            - P(Product defect) = 0.001 (0.1% defect rate)
            - P(Meeting runs over) = 0.8 (80% of meetings run long!)
            
            **🚨 Red Flag:** If someone tells you there's a 120% chance of something, they don't understand probability!
            """)

        st.markdown("---")

        # Rule 2
        st.markdown("**2️⃣ The Addition Rule: Probability of 'A OR B'**")
        
        st.markdown("""
        **Formula:** P(A or B) = P(A) + P(B) - P(A and B)
        
        **Why subtract P(A and B)?** Because when events can happen together, we're double-counting the overlap!
        """)

        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 Simple Example</h4>
                <p><strong>Scenario:</strong> Drawing a card from a deck</p>
                <p><strong>Question:</strong> What's P(Red OR Face card)?</p>
                <ul>
                    <li>P(Red) = 26/52 = 0.5</li>
                    <li>P(Face card) = 12/52 = 0.23</li>
                    <li>P(Red AND Face) = 6/52 = 0.12</li>
                </ul>
                <p><strong>Answer:</strong> 0.5 + 0.23 - 0.12 = 0.61</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **💼 Business Application:**
            
            **Scenario:** Marketing campaign success
            - P(Email opened) = 0.25
            - P(Website visited) = 0.15  
            - P(Both) = 0.08
            
            **Question:** P(Customer engaged)?
            **Answer:** 0.25 + 0.15 - 0.08 = 0.32
            
            **Insight:** 32% of customers will engage somehow, even though individual channels have lower rates!
            """)

        st.markdown("---")

        # Rule 3
        st.markdown("**3️⃣ The Multiplication Rule: Probability of 'A AND B'**")
        
        st.markdown("""
        **Formula:** P(A and B) = P(A) × P(B|A)
        
        **Translation:** The probability of both events = Probability of first event × Probability of second event given first happened
        """)

        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 Independent Events</h4>
                <p><strong>When events don't affect each other:</strong></p>
                <p>P(A and B) = P(A) × P(B)</p>
                <p><strong>Example:</strong> Two coin flips</p>
                <ul>
                    <li>P(First heads) = 0.5</li>
                    <li>P(Second heads) = 0.5</li>
                    <li>P(Both heads) = 0.5 × 0.5 = 0.25</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 Dependent Events</h4>
                <p><strong>When first event changes the second:</strong></p>
                <p>P(A and B) = P(A) × P(B|A)</p>
                <p><strong>Example:</strong> Drawing cards without replacement</p>
                <ul>
                    <li>P(First ace) = 4/52</li>
                    <li>P(Second ace | First ace) = 3/51</li>
                    <li>P(Both aces) = (4/52) × (3/51) = 0.0045</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("##### 🎮 Interactive Learning: Practice the Fundamentals")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🧮 Understanding the Numbers</h4>
                <p>Use this calculator to build intuition about probability values:</p>
                <ul>
                    <li><strong>Fair outcomes:</strong> Each outcome equally likely</li>
                    <li><strong>Exact probability:</strong> 1 ÷ (number of sides)</li>
                    <li><strong>Greater than:</strong> Count favorable outcomes ÷ total</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            # Interactive probability calculator
            st.markdown("**🧮 Try It: Basic Probability Calculator**")
        
            # Dice probability demo
            dice_sides = st.selectbox("Dice sides:", [4, 6, 8, 10, 12, 20], index=1)
            target_number = st.slider("Target number:", 1, dice_sides, dice_sides//2)
        
            prob_exact = 1/dice_sides
            prob_greater = max(0, (dice_sides - target_number) / dice_sides)
            prob_less = (target_number - 1) / dice_sides
        
            st.write(f"**Probability of rolling exactly {target_number}:** {prob_exact:.3f} ({prob_exact:.1%})")
            st.write(f"**Probability of rolling > {target_number}:** {prob_greater:.3f} ({prob_greater:.1%})")
            st.write(f"**Probability of rolling < {target_number}:** {prob_less:.3f} ({prob_less:.1%})")

            # Add interpretation
            if prob_exact > 0.1:
                st.info("💡 High probability - this outcome is quite likely!")
            elif prob_exact > 0.05:
                st.info("💡 Moderate probability - this could easily happen")
            else:
                st.info("💡 Low probability - this is relatively rare")

        # Conditional Probability Section
        st.markdown("---")
        st.markdown("##### 🔗 Conditional Probability: When Information Changes Everything")
    
        st.markdown("""
        **The Power of Additional Information**
        
        Imagine you're told "a customer visited your website." That's useful. Now you're told "a customer visited your website AND spent 5+ minutes browsing." Suddenly, your prediction about whether they'll buy changes dramatically! This is conditional probability in action.
        
        **Key Concept:** P(A|B) = "Probability of A given that B has occurred"
        
        **Why it matters:** In business, you rarely make decisions with no information. You always have some context that changes the probabilities.
        """)

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 How Conditional Probability Works</h4>
                <p><strong>Formula:</strong> P(A|B) = P(A and B) ÷ P(B)</p>
                <p><strong>Intuition:</strong> Of all the times B happens, what fraction also has A?</p>
                <p><strong>Example:</strong> Of all website visitors (B), what fraction make a purchase (A)?</p>
                <p><strong>Key insight:</strong> We're narrowing our focus to only the cases where B occurred</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **💼 Business Examples:**
            
            **Marketing Context:**
            - P(Purchase | Email opened) vs P(Purchase)
            - P(Churn | Support ticket) vs P(Churn)
            
            **Quality Control:**
            - P(Defect | Machine overheating) vs P(Defect)
            
            **Sales:**
            - P(Sale | Product demo given) vs P(Sale)
            
            **Key Insight:** Conditional probabilities are usually very different from overall probabilities!
            """)

        st.info("""
        **🎯 Real Business Impact:**
        
        A company found that P(Customer purchase) = 3% overall, but P(Customer purchase | Viewed product video) = 15%.
        
        **Business Decision:** Invest heavily in product videos! The conditional probability shows 5x higher conversion rates.
        """)

        st.markdown("##### 🚀 Why These Fundamentals Matter in Business")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            **🎯 Decision Making Under Uncertainty**
            
            Every business decision involves uncertainty:
            - Will this product succeed?
            - Should we expand to this market? 
            - How much inventory should we stock?
            
            Probability provides the mathematical framework to quantify uncertainty and make better decisions.
            """)

        with col2:
            st.markdown("""
            **📊 Risk Assessment and Management**
            
            Understanding probability helps you:
            - Identify the most likely risks
            - Calculate expected outcomes
            - Compare different strategies objectively
            - Communicate uncertainty clearly to stakeholders
            """)

        st.success("""
        **🧠 Key Takeaways from Fundamentals:**
        
        1. **Sample Space:** Always identify all possible outcomes first
        2. **Range Rule:** Probabilities must be between 0 and 1
        3. **Addition Rule:** For "OR" questions, add probabilities but subtract overlaps  
        4. **Multiplication Rule:** For "AND" questions, multiply probabilities
        5. **Conditional Probability:** Additional information changes everything
        6. **Business Value:** Probability quantifies uncertainty for better decision-making
        """)

    with tabs[1]:
        st.markdown("#### 🧮 Bayes' Theorem: Updating Your Beliefs")

        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); border-radius: 15px; padding: 1.2rem; margin: 0.8rem 0; border-left: 5px solid #4a90e2; backdrop-filter: blur(10px); box-shadow: 0 4px 16px rgba(0,0,0,0.1);">
            <h3 style="color: #4a90e2; font-size: 1.1rem; margin-bottom: 0.6rem;">🔗 From Probability Rules to Belief Updating</h3>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Probability Foundation:</strong> You've learned basic probability rules for calculating simple scenarios.</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Bayes Bridge:</strong> Now we tackle the most important real-world problem: How do you update your beliefs when you get new information?</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Key Shift:</strong> From static probability calculations to dynamic belief updating with evidence.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("##### 📈 What is Bayes' Theorem? The Investment Analyst's Toolkit")
    
        st.markdown("""
        **The Big Challenge: Making Decisions with Evolving Information**
    
        Imagine you're a financial analyst evaluating whether to recommend a stock. Initially, based on the company's fundamentals, you think there's a 40% chance it will outperform the market this year (your "prior belief").
        
        Then the company releases quarterly earnings that beat expectations by 15% (new evidence). How should this change your recommendation?
        
        **This is exactly what Bayes' theorem solves** - how to mathematically update your beliefs when new evidence arrives.
        """)

        st.markdown("##### 🧮 The Formula Broken Down: Finance Edition")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">📊 The Bayes Formula</h4>
                <p><strong>P(A|B) = P(B|A) × P(A) / P(B)</strong></p>
                <p><strong>In Finance Terms:</strong></p>
                <ul>
                    <li><strong>P(A|B):</strong> Updated probability stock outperforms AFTER seeing earnings</li>
                    <li><strong>P(B|A):</strong> Probability of strong earnings IF stock will outperform</li>
                    <li><strong>P(A):</strong> Original belief stock will outperform (40%)</li>
                    <li><strong>P(B):</strong> Overall probability of any company beating earnings</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🎯 The Three Key Components</h4>
                <p><strong>1. Prior Belief (P(A)):</strong> Your initial assessment before new info</p>
                <p><strong>2. Likelihood (P(B|A)):</strong> How likely the evidence is if your belief is true</p>
                <p><strong>3. Evidence (P(B)):</strong> How common this evidence is overall</p>
                <p><strong>Result:</strong> Posterior belief - your updated assessment</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("##### 💡 Why Bayes is Crucial for Financial Decision Making")

        st.markdown("""
        **Every day in finance, you're updating beliefs with new information:**
        
        **🏦 Portfolio Management:**
        - Economic data releases → Update sector outlook
        - Company announcements → Adjust individual stock views  
        - Market movements → Refine risk assessments
        
        **💰 Risk Assessment:**
        - Credit reports → Update default probabilities
        - Market volatility → Adjust risk models
        - Regulatory changes → Modify compliance strategies
        
        **📊 Trading Decisions:**
        - Technical indicators → Update price direction beliefs
        - Volume patterns → Adjust momentum assessments
        - News sentiment → Modify market timing
        """)

        st.markdown("##### 🎯 The Power of Base Rates: Why Most Analysts Get This Wrong")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">🚨 The Base Rate Trap</h4>
                <p><strong>Scenario:</strong> A "hot tip" stock screening tool claims 90% accuracy</p>
                <p><strong>Reality:</strong> Only 5% of stocks actually outperform dramatically</p>
                <p><strong>What happens:</strong></p>
                <ul>
                    <li>Tool screens 1000 stocks</li>
                    <li>50 will actually outperform (5%)</li>
                    <li>Tool correctly identifies 45 of these (90%)</li>
                    <li>But also flags 95 false positives (10% of 950)</li>
                    <li><strong>Result:</strong> 140 "buy" signals, only 45 correct = 32% accuracy!</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **💡 The Key Insight: Base Rates Matter More Than Tool Accuracy**
            
            This is why:
            - Most "hot stock tips" fail
            - Technical analysis often disappoints
            - Market timing is so difficult
            - Index investing often beats active management
            
            **Bayes teaches us:** Even very accurate signals can be mostly wrong when the underlying event is rare.
            
            **Smart investors:** Always consider how common success is before acting on any signal.
            """)

        st.markdown("---")

        # Interactive Bayes Calculator - Finance Version
        st.markdown("##### 🧪 Interactive Bayes Calculator: Credit Risk Assessment")

        st.markdown("""
        **Scenario:** You're a loan officer evaluating credit applications. Your bank has a screening algorithm, 
        but you need to understand what a positive/negative result really means for default risk.
        """)

        col1, col2 = st.columns(2)
    
        with col1:
            st.markdown("**📊 Credit Scenario Settings:**")
            default_rate = st.slider("Historical default rate in economy (%):", 0.5, 15.0, 3.0, 0.1)
            algorithm_sensitivity = st.slider("Algorithm sensitivity (catches actual defaults):", 80.0, 99.9, 85.0, 0.1)
            algorithm_specificity = st.slider("Algorithm specificity (correctly identifies good credits):", 80.0, 99.9, 75.0, 0.1)
        
            # Convert to probabilities
            p_default = default_rate / 100
            p_flagged_given_default = algorithm_sensitivity / 100
            p_clear_given_good = algorithm_specificity / 100
            p_flagged_given_good = 1 - p_clear_given_good
        
            # Calculate Bayes result
            p_flagged = (p_flagged_given_default * p_default) + (p_flagged_given_good * (1 - p_default))
            p_default_given_flagged = (p_flagged_given_default * p_default) / p_flagged
            p_default_given_clear = (1 - p_flagged_given_default) * p_default / (1 - p_flagged)
        
        with col2:
            st.markdown("**📈 Risk Assessment Results:**")
            st.metric("If algorithm FLAGS applicant:", f"{p_default_given_flagged:.1%} default risk")
            st.metric("If algorithm CLEARS applicant:", f"{p_default_given_clear:.1%} default risk")
            
            # Risk level assessment
            if p_default_given_flagged > 0.15:
                st.error("🚨 High Risk - Flagged applications need careful review")
            elif p_default_given_flagged > 0.08:
                st.warning("⚠️ Moderate Risk - Additional verification recommended") 
            else:
                st.success("✅ Low Risk - Standard processing acceptable")

            # Business impact
            expected_loss_flagged = p_default_given_flagged * 100000  # Assume $100k average loan
            expected_loss_clear = p_default_given_clear * 100000
            
            st.markdown("**💰 Expected Loss per $100K loan:**")
            st.write(f"- Flagged applicants: ${expected_loss_flagged:,.0f}")
            st.write(f"- Cleared applicants: ${expected_loss_clear:,.0f}")

        # Key insights for the finance scenario
        st.info(f"""
        **🎯 Key Business Insights:**
        
        1. **Base Rate Impact:** With {default_rate:.1f}% overall default rate, even good algorithms generate false alarms
        2. **Risk Differentiation:** Algorithm creates {p_default_given_flagged/p_default_given_clear:.1f}x risk difference between flagged and cleared applicants  
        3. **Economic Value:** Expected loss difference of ${(expected_loss_flagged-expected_loss_clear):,.0f} per loan justifies screening costs
        
        **Strategic Implications:** The algorithm's value isn't just accuracy—it's how much it changes your risk assessment!
        """)

        st.markdown("##### 🏦 Real-World Finance Applications of Bayes")

        # Application examples
        bayes_applications = st.tabs(["📈 Stock Analysis", "🏠 Real Estate", "💳 Fraud Detection", "📊 Portfolio Management"])

        with bayes_applications[0]:
            st.markdown("**📈 Stock Fundamental Analysis with Bayes**")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("""
                **The Investment Process:**
                1. **Prior Belief:** Based on P/E ratio, debt levels, industry trends
                2. **New Evidence:** Quarterly earnings, management guidance, analyst revisions  
                3. **Updated Belief:** Combine prior assessment with new information
                4. **Decision:** Buy, hold, or sell based on updated probability
                """)
            
            with col2:
                st.markdown("""
                **Example Calculation:**
                - **Prior:** 30% chance of outperforming market
                - **Evidence:** Beat earnings by 20%
                - **Likelihood:** 70% of outperformers beat earnings this much
                - **Base rate:** 25% of all companies beat earnings by 20%
                - **Updated:** 42% chance of outperforming
                
                **Decision:** Moderate buy signal - increased confidence
                """)

        with bayes_applications[1]:
            st.markdown("**🏠 Real Estate Investment Analysis**")
            
            st.markdown("""
            **Market Assessment Process:**
            
            **Initial Assessment:** Property in neighborhood with 15% annual appreciation history
            
            **New Evidence Arrives:**
            - Major employer announces expansion nearby
            - New transit line approved  
            - Property tax assessments increase 8%
            
            **Bayes Update:**
            - **Prior belief:** 15% appreciation likely
            - **Evidence likelihood:** 80% chance of strong evidence if market will be hot
            - **Base rate:** Only 30% of neighborhoods get this much positive news
            - **Updated belief:** 35% chance of strong appreciation
            
            **Investment Decision:** Stronger buy signal, but factor in increased competition
            """)

        with bayes_applications[2]:
            st.markdown("**💳 Credit Card Fraud Detection**")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("""
                **Transaction Flags:**
                - Unusual location (far from home)
                - High amount ($2,000+ vs $50 average)
                - Merchant category (electronics)
                - Time (3 AM transaction)
                """)
            
            with col2:
                st.markdown("""
                **Bayes Calculation:**
                - **Base fraud rate:** 0.1% of transactions
                - **Flag accuracy:** 60% of fraud has these patterns
                - **False positive rate:** 2% of legitimate transactions flagged
                - **Result:** Flagged transaction = 3% actual fraud probability
                
                **Business Action:** Require additional verification, don't auto-decline
                """)

        with bayes_applications[3]:
            st.markdown("**📊 Dynamic Portfolio Rebalancing**")
            
            st.markdown("""
            **Continuous Belief Updates:**
            
            **Market Regime Detection:**
            - **Initial belief:** 70% probability we're in a bull market
            - **New evidence:** Volatility spike, yield curve flattening
            - **Updated belief:** 45% probability still in bull market
            - **Portfolio action:** Reduce equity allocation, increase defensive positions
            
            **Sector Rotation:**
            - **Technology sector prior:** 25% chance of outperforming
            - **Evidence:** Fed signals rate cuts, AI breakthrough announced
            - **Updated belief:** 40% chance of tech outperformance  
            - **Action:** Increase tech allocation within risk limits
            """)

        st.markdown("##### 🎯 The Bayes Mindset: Key Principles for Finance Professionals")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            **🧠 Thinking Like a Bayesian:**
            
            1. **Start with base rates** - What's the historical frequency?
            2. **Weight evidence appropriately** - How reliable is this signal?
            3. **Update incrementally** - Don't overreact to single data points
            4. **Consider alternative explanations** - Could this evidence mean something else?
            5. **Quantify uncertainty** - Express beliefs as probabilities, not certainties
            """)

        with col2:
            st.markdown("""
            **⚠️ Common Bayes Mistakes in Finance:**
            
            1. **Ignoring base rates** - Chasing rare events
            2. **Overweighting recent evidence** - Recency bias
            3. **Confirmation bias** - Only seeking supporting evidence  
            4. **False precision** - Pretending to know exact probabilities
            5. **Static thinking** - Failing to update with new information
            """)

        st.success("""
        **🧠 Key Takeaways from Bayes' Theorem:**
        
        1. **Dynamic Beliefs:** Your initial assessment should change with new evidence
        2. **Base Rates Matter:** Rare events stay rare even with strong evidence
        3. **Evidence Quality:** Consider how reliable your information source is
        4. **Quantified Updates:** Use math, not gut feelings, to update beliefs
        5. **Incremental Learning:** Small updates with each piece of evidence
        6. **Business Value:** Better decisions through systematic belief updating
        
        **🎯 Finance Application:** Whether evaluating stocks, assessing risk, or timing markets, Bayes provides the framework for incorporating new information systematically rather than reactively.
        """)

    with tabs[2]:
        st.markdown("#### 📊 Probability Distributions: Modeling Uncertainty")

        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); border-radius: 15px; padding: 1.2rem; margin: 0.8rem 0; border-left: 5px solid #4a90e2; backdrop-filter: blur(10px); box-shadow: 0 4px 16px rgba(0,0,0,0.1);">
            <h3 style="color: #4a90e2; font-size: 1.1rem; margin-bottom: 0.6rem;">🔗 From Single Probabilities to Probability Landscapes</h3>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Bayes Foundation:</strong> You've learned to update beliefs with single pieces of evidence.</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Distributions Bridge:</strong> Now we model entire ranges of outcomes - not just "will it happen?" but "what's the full spectrum of possibilities?"</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Key Shift:</strong> From point estimates to understanding the complete uncertainty landscape.</p>
        </div>
        """, unsafe_allow_html=True)
    
        st.markdown("##### 💹 Why Distributions Are Essential in Finance")
    
        st.markdown("""
        **From Single Numbers to Risk Profiles**
    
        Consider two investment strategies:
        - **Strategy A:** Expected return of 8% 
        - **Strategy B:** Expected return of 8%
        
        They look identical, right? But what if Strategy A's returns range from 6-10%, while Strategy B's range from -20% to +36%? 
        Same expected return, completely different risk profiles!
        
        **This is why distributions matter:** They show you the full landscape of possibilities, not just the average.
        """)

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">📈 What Distributions Tell You</h4>
                <p><strong>1. Most Likely Outcomes:</strong> Where does the peak occur?</p>
                <p><strong>2. Variability:</strong> How spread out are the possibilities?</p>
                <p><strong>3. Extreme Scenarios:</strong> What are the tail risks?</p>
                <p><strong>4. Asymmetry:</strong> Is risk balanced or skewed one direction?</p>
                <p><strong>5. Confidence Ranges:</strong> What outcomes fall within specific probabilities?</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **🏦 Critical Finance Applications:**
            
            **Risk Management:**
            - Value at Risk (VaR) calculations
            - Stress testing portfolios
            - Setting appropriate risk limits
            
            **Pricing & Valuation:**
            - Option pricing models
            - Credit risk assessments  
            - Insurance premium calculations
            
            **Strategic Planning:**
            - Revenue forecasting ranges
            - Capital allocation decisions
            - Scenario analysis
            """)

        st.markdown("##### 🎯 The Distribution Selection Framework")

        st.markdown("""
        **How to Choose the Right Distribution - A Finance Professional's Guide:**
        """)

        # Decision framework
        framework_tabs = st.tabs(["🎯 Selection Criteria", "📊 Common Patterns", "⚠️ Selection Mistakes"])

        with framework_tabs[0]:
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("""
                **🔍 Ask These Key Questions:**
                
                1. **What type of outcomes?**
                   - Discrete (countable): Use Binomial or Poisson
                   - Continuous (measurable): Use Normal or Uniform
                
                2. **What generates the randomness?**
                   - Success/failure trials → Binomial
                   - Rare events over time → Poisson
                   - Natural variation → Normal
                   - No information → Uniform
                
                3. **What parameters do you know?**
                   - Historical mean & std dev → Normal
                   - Success rate & trial count → Binomial
                   - Average event rate → Poisson
                   - Min & max bounds only → Uniform
                """)
            
            with col2:
                st.markdown("""
                **💡 Finance-Specific Guidance:**
                
                **Stock Returns:** Usually Normal (short-term) or heavy-tailed distributions (long-term)
                
                **Default Events:** Binomial for portfolio of loans, Poisson for rare systemic events
                
                **Trading Volume:** Often Poisson-like for institutional block trades
                
                **Interest Rate Changes:** Normal for small changes, heavy-tailed for crises
                
                **Cryptocurrency:** Uniform might be reasonable when truly no information exists
                """)

        with framework_tabs[1]:
            st.markdown("**📊 Common Financial Patterns & Their Distributions:**")
            
            patterns_data = {
                "Financial Phenomenon": ["Daily Stock Returns", "Credit Defaults", "Trading Errors", "Market Crashes", "Option Expiries"],
                "Best Distribution": ["Normal", "Binomial", "Poisson", "Heavy-Tailed", "Binomial"],
                "Why This Distribution": [
                    "Central Limit Theorem - many small factors",
                    "Fixed portfolio, binary outcome per loan", 
                    "Rare events occurring randomly over time",
                    "Fat tails capture extreme events better",
                    "Each option either expires worthless or not"
                ],
                "Key Parameters": ["μ (return), σ (volatility)", "n (loans), p (default rate)", "λ (error rate)", "μ, σ, skew, kurtosis", "n (options), p (expire worthless)"]
            }
            
            patterns_df = pd.DataFrame(patterns_data)
            st.dataframe(patterns_df, use_container_width=True, hide_index=True)

        with framework_tabs[2]:
            st.markdown("**⚠️ Common Distribution Selection Mistakes in Finance:**")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("""
                **🚨 Mistake 1: Always Assuming Normal**
                - **Problem:** Real markets have fat tails and skewness
                - **Reality:** Normal underestimates extreme events
                - **Fix:** Test for normality, consider alternatives
                
                **🚨 Mistake 2: Ignoring Time Dependence**
                - **Problem:** Using same distribution for all time horizons
                - **Reality:** Volatility changes with time period
                - **Fix:** Adjust parameters for time scaling
                """)
            
            with col2:
                st.markdown("""
                **🚨 Mistake 3: Using Wrong Parameters**
                - **Problem:** Historical average ≠ future expectation
                - **Reality:** Market regimes change
                - **Fix:** Update parameters regularly, consider regime shifts
                
                **🚨 Mistake 4: Single Distribution Thinking**
                - **Problem:** Assuming one distribution fits all scenarios
                - **Reality:** Markets can shift between different patterns  
                - **Fix:** Use mixture models or regime-switching approaches
                """)

        st.markdown("---")

        st.markdown("##### 🔍 Interactive Distribution Explorer")

        st.markdown("""
        **Choose a distribution to explore with finance-focused examples and explanations:**
        """)
    
        # Distribution explorer
        dist_choice = st.selectbox("Choose a distribution to explore:", 
                                  ["Normal (Bell Curve)", "Binomial (Success/Failure)", 
                                   "Poisson (Rare Events)", "Uniform (Equal Chances)"])
    
        if dist_choice == "Normal (Bell Curve)":
            st.markdown("##### 🔔 Normal Distribution: The Foundation of Modern Finance")
            
            st.markdown("""
            **Why the Normal Distribution Dominates Finance Theory:**
            
            The normal distribution (Gaussian or bell curve) is everywhere in finance - from the Black-Scholes option pricing model to modern portfolio theory. But why is this mathematical pattern so fundamental?
            
            **The Central Limit Theorem Magic:** When many independent factors affect an outcome, the result tends toward a normal distribution. Stock prices are influenced by thousands of investors, economic factors, and news events - perfect conditions for normality.
            """)

            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("""
                <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                    <h4 style="color: #4a90e2;">📊 Normal Distribution Parameters</h4>
                    <p><strong>μ (mu) - Mean:</strong> The center/average return</p>
                    <p><strong>σ (sigma) - Std Dev:</strong> The volatility/risk level</p>
                    <p><strong>68-95-99.7 Rule:</strong></p>
                    <ul>
                        <li>68% of returns within 1σ of mean</li>
                        <li>95% within 2σ (95% confidence interval)</li>
                        <li>99.7% within 3σ (extreme events)</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("**🎛️ Interactive Controls:**")
                mean = st.slider("Mean Return (%):", -10.0, 10.0, 8.0, 0.5, key="normal_mean")
                std = st.slider("Volatility (Standard Deviation %):", 0.1, 25.0, 12.0, 0.5, key="normal_std")
                
                # Calculate key statistics
                prob_loss = 1 - (1 + erf(mean / (std * np.sqrt(2)))) / 2
                prob_large_gain = 1 - (1 + erf((mean - 20) / (std * np.sqrt(2)))) / 2
                
                st.markdown(f"""
                **📊 Risk Metrics:**
                - **Probability of Loss:** {prob_loss:.1%}
                - **Probability of >20% gain:** {prob_large_gain:.1%}
                - **95% Confidence Range:** {mean - 2*std:.1f}% to {mean + 2*std:.1f}%
                """)
        
            with col2:
                # Generate normal distribution
                x = np.linspace(mean - 4*std, mean + 4*std, 1000)
                y = (1/(std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / std) ** 2)
        
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Return Distribution', 
                                        line=dict(color='#4a90e2', width=3), fill='tozeroy'))
                
                # Add confidence intervals
                x_95 = x[(x >= mean - 2*std) & (x <= mean + 2*std)]
                y_95 = (1/(std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_95 - mean) / std) ** 2)
                fig.add_trace(go.Scatter(x=x_95, y=y_95, mode='lines', name='95% Confidence', 
                                        line=dict(color='orange', width=2), fill='tozeroy'))
                
                fig.update_layout(title=f"Stock Returns: μ={mean}%, σ={std}%", 
                                 xaxis_title="Annual Return (%)", yaxis_title="Probability Density", height=400)
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("##### 💼 Normal Distribution in Finance Practice")

            finance_normal_tabs = st.tabs(["📈 Stock Returns", "📊 Portfolio Theory", "⚠️ Limitations"])

            with finance_normal_tabs[0]:
                st.markdown("""
                **Stock Return Modeling:**
                
                **Daily Returns:** Often approximately normal
                - **Example:** S&P 500 daily returns ≈ Normal(0.03%, 1.1%)
                - **Interpretation:** 68% of days see returns between -1.07% and +1.13%
                - **Business Use:** Risk management, position sizing
                
                **Annual Returns:** Less normal, but still useful
                - **Example:** S&P 500 annual returns ≈ Normal(10%, 16%)
                - **Interpretation:** 68% of years see returns between -6% and +26%
                - **Business Use:** Long-term planning, retirement calculations
                """)

            with finance_normal_tabs[1]:
                st.markdown("""
                **Modern Portfolio Theory:**
                
                **Core Assumption:** Asset returns are normally distributed
                - **Benefit:** Mathematical tractability, closed-form solutions
                - **Applications:** Mean-variance optimization, efficient frontier
                - **Practical Impact:** Forms basis of most portfolio management software
                
                **Risk-Return Relationship:**
                - **Higher μ:** Higher expected returns
                - **Higher σ:** Higher risk, requires higher expected return
                - **Sharpe Ratio:** (μ - risk-free rate) / σ measures risk-adjusted return
                """)

            with finance_normal_tabs[2]:
                st.markdown("""
                **When Normal Fails - Real Market Behavior:**
                
                **Fat Tails:** Markets crash more often than normal predicts
                - **1987 Black Monday:** -22% drop should be 1-in-billion event
                - **Reality:** Extreme events happen every few years
                
                **Skewness:** Market crashes (left tail) worse than booms (right tail)
                - **Normal assumption:** Symmetric around mean
                - **Reality:** Returns often negatively skewed
                
                **Clustering:** Volatility comes in waves
                - **Normal assumption:** Independent returns
                - **Reality:** High volatility periods cluster together
                """)
    
        elif dist_choice == "Binomial (Success/Failure)":
            st.markdown("##### 🎯 Binomial Distribution: Counting Financial Successes")
            
            st.markdown("""
            **The Binary Nature of Many Financial Decisions:**
            
            Finance is full of yes/no, success/failure scenarios: Does the loan default? Does the stock outperform? Does the client renew? The binomial distribution models these perfectly when you have:
            
            **Key Requirements:**
            1. **Fixed number of trials** (n loans, n trades, n clients)
            2. **Independent outcomes** (one loan default doesn't affect another)  
            3. **Constant probability** (each trial has same success rate)
            4. **Binary results** (success or failure, no middle ground)
            """)

            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("""
                <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                    <h4 style="color: #4a90e2;">🎯 Binomial Parameters</h4>
                    <p><strong>n:</strong> Number of trials (loans, trades, etc.)</p>
                    <p><strong>p:</strong> Probability of success on each trial</p>
                    <p><strong>Expected successes:</strong> n × p</p>
                    <p><strong>Variance:</strong> n × p × (1-p)</p>
                    <p><strong>Standard deviation:</strong> √[n × p × (1-p)]</p>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("**🎛️ Portfolio Parameters:**")
                n_trials = st.slider("Number of investments/loans:", 5, 200, 50, key="binom_n")
                prob_success = st.slider("Success probability per investment:", 0.05, 0.95, 0.75, 0.01, key="binom_p")
                
                # Calculate key statistics
                expected_successes = n_trials * prob_success
                std_successes = np.sqrt(n_trials * prob_success * (1 - prob_success))
                prob_all_success = prob_success ** n_trials
                prob_no_success = (1 - prob_success) ** n_trials
                
                st.markdown(f"""
                **📊 Portfolio Outcomes:**
                - **Expected successes:** {expected_successes:.1f}
                - **Standard deviation:** {std_successes:.1f}
                - **Success rate:** {expected_successes/n_trials:.1%}
                - **Prob of total success:** {prob_all_success:.2%}
                - **Prob of total failure:** {prob_no_success:.2%}
                """)

            with col2:
                # Generate binomial distribution
                x_vals = np.arange(0, n_trials + 1)
                from scipy.stats import binom
                y_vals = binom.pmf(x_vals, n_trials, prob_success)
        
                fig = go.Figure()
                fig.add_trace(go.Bar(x=x_vals, y=y_vals, marker_color='#4a90e2', name='Probability'))
                
                # Highlight expected value
                fig.add_vline(x=expected_successes, line_dash="dash", line_color="red", 
                              annotation_text=f"Expected: {expected_successes:.1f}")
                              
                fig.update_layout(title=f"Portfolio Outcomes: n={n_trials}, p={prob_success:.2f}",
                                 xaxis_title="Number of Successful Investments", yaxis_title="Probability", height=400)
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("##### 💼 Binomial Applications in Finance")

            binomial_apps = st.tabs(["🏦 Credit Portfolio", "📊 Trading Strategy", "💰 Insurance Claims"])

            with binomial_apps[0]:
                st.markdown("""
                **Credit Portfolio Risk Management:**
                
                **Scenario:** Bank has 100 loans, each with 5% default probability
                
                **Key Questions Binomial Answers:**
                - **Expected defaults:** 100 × 0.05 = 5 loans
                - **Standard deviation:** √(100 × 0.05 × 0.95) = 2.18 loans  
                - **95% confidence range:** 1 to 9 defaults likely
                - **Extreme risk:** >15 defaults has <0.1% probability
                
                **Business Applications:**
                - **Capital reserves:** Set aside for unexpected default clusters
                - **Portfolio diversification:** Reduce concentration risk
                - **Pricing:** Higher rates for portfolios with higher p
                """)

            with binomial_apps[1]:
                st.markdown("""
                **Trading Strategy Performance:**
                
                **Scenario:** Algorithmic trading strategy with 60% win rate over 50 trades
                
                **Performance Analysis:**
                - **Expected wins:** 50 × 0.60 = 30 trades
                - **Standard deviation:** √(50 × 0.60 × 0.40) = 3.46 trades
                - **Success range:** 23-37 winning trades is normal
                - **Strategy failure:** <20 wins suggests strategy breakdown
                
                **Strategic Insights:**
                - **Sample size matters:** Need many trades to assess true performance
                - **Variance is significant:** Don't judge strategy on short runs
                - **Statistical significance:** How sure are we the edge is real?
                """)

            with binomial_apps[2]:
                st.markdown("""
                **Insurance Claims Modeling:**
                
                **Scenario:** Insurance company with 1000 policies, 3% annual claim rate
                
                **Risk Assessment:**
                - **Expected claims:** 1000 × 0.03 = 30 claims/year
                - **Standard deviation:** √(1000 × 0.03 × 0.97) = 5.39 claims
                - **Normal range:** 19-41 claims per year  
                - **Crisis planning:** >50 claims has <0.1% probability
                
                **Business Planning:**
                - **Premium pricing:** Must cover expected claims plus variance
                - **Reserve requirements:** Hold capital for claim fluctuations
                - **Reinsurance decisions:** Transfer tail risk to other insurers
                """)
    
        elif dist_choice == "Poisson (Rare Events)":
            st.markdown("##### 📊 Poisson Distribution: Modeling Rare Financial Events")
            
            st.markdown("""
            **When Rare Events Matter Most:**
            
            In finance, the most important events are often the rarest: market crashes, bank failures, cyber attacks, regulatory changes. The Poisson distribution specializes in modeling these low-probability, high-impact events that occur randomly over time.
            
            **Perfect Poisson Scenarios in Finance:**
            - Events happen independently over time/space
            - Average rate is known but timing is random  
            - Events are rare relative to observation period
            - No memory effect (past events don't influence future)
            """)

            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("""
                <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                    <h4 style="color: #4a90e2;">⚡ Poisson Parameters</h4>
                    <p><strong>λ (lambda):</strong> Average rate of events per time period</p>
                    <p><strong>Mean = λ:</strong> Expected number of events</p>
                    <p><strong>Variance = λ:</strong> Spread equals the mean</p>
                    <p><strong>Special property:</strong> As λ increases, shape approaches normal</p>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("**🎛️ Risk Parameters:**")
                lambda_rate = st.slider("Average events per year (λ):", 0.5, 15.0, 3.0, 0.1, key="poisson_lambda")
                time_period = st.slider("Time horizon (years):", 1, 10, 1, key="poisson_time")
                
                # Adjust lambda for time period
                lambda_adjusted = lambda_rate * time_period
                max_events = min(25, int(lambda_adjusted * 3 + 10))

                from scipy.stats import poisson
                prob_zero = poisson.pmf(0, lambda_adjusted)
                prob_more_than_5 = 1 - poisson.cdf(5, lambda_adjusted)
                prob_extreme = 1 - poisson.cdf(lambda_adjusted + 3*np.sqrt(lambda_adjusted), lambda_adjusted)
                
                st.markdown(f"""
                **📊 Risk Assessment:**
                - **Expected events:** {lambda_adjusted:.1f}
                - **Std deviation:** {np.sqrt(lambda_adjusted):.1f}
                - **Prob of zero events:** {prob_zero:.1%}
                - **Prob of >5 events:** {prob_more_than_5:.1%}
                - **Prob extreme scenario:** {prob_extreme:.1%}
                """)

            with col2:
                # Generate Poisson distribution
                x_vals = np.arange(0, max_events + 1)
                y_vals = poisson.pmf(x_vals, lambda_adjusted)
        
                fig = go.Figure()
                fig.add_trace(go.Bar(x=x_vals, y=y_vals, marker_color='#4a90e2', name='Probability'))
                
                # Highlight expected value and extreme values
                fig.add_vline(x=lambda_adjusted, line_dash="dash", line_color="red", 
                              annotation_text=f"Expected: {lambda_adjusted:.1f}")
                              
                fig.update_layout(title=f"Rare Events Over {time_period} Year(s): λ={lambda_rate}/year",
                                 xaxis_title="Number of Events", yaxis_title="Probability", height=400)
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("##### 💼 Poisson Applications in Finance")

            poisson_apps = st.tabs(["💥 Market Crashes", "🏛️ Bank Failures", "🔒 Cyber Attacks", "📰 News Events"])

            with poisson_apps[0]:
                st.markdown("""
                **Market Crash Modeling:**
                
                **Historical Analysis:** Major market corrections (>20% drops)
                - **S&P 500 since 1950:** ~1.2 major corrections per decade
                - **Poisson model:** λ = 1.2 per 10 years = 0.12 per year
                
                **Risk Planning Applications:**
                - **10-year probability of zero crashes:** 30% (rare but possible)
                - **Probability of ≥2 crashes in decade:** 34% (significant risk)
                - **Worst-case scenario:** >4 crashes in decade = 1.4% probability
                
                **Strategic Implications:**
                - **Portfolio construction:** Build in crash protection
                - **Rebalancing frequency:** More frequent during volatile periods
                - **Cash reserves:** Maintain dry powder for opportunities
                """)

            with poisson_apps[1]:
                st.markdown("""
                **Systemic Banking Risk:**
                
                **FDIC Bank Failures:** Historical rate ≈ 15 per year (normal times)
                
                **Crisis vs Normal Times:**
                - **Normal periods:** λ = 15/year, mostly small community banks
                - **Crisis periods:** λ = 150/year (2008-2009), includes major institutions
                - **Post-crisis:** λ = 5/year, enhanced regulation effect
                
                **Regulatory Applications:**
                - **Deposit insurance pricing:** Based on expected failure rates
                - **Stress testing:** Model correlated vs independent failures
                - **Capital requirements:** Buffer for system-wide events
                """)

            with poisson_apps[2]:
                st.markdown("""
                **Cybersecurity Risk Assessment:**
                
                **Financial Sector Cyber Attacks:** Average 2.5 significant events per firm per year
                
                **Cost-Benefit Analysis:**
                - **Expected annual attacks:** 2.5 with avg cost $2M = $5M expected loss
                - **Probability of zero attacks:** 8.2% (don't count on it)
                - **Probability of ≥5 attacks:** 12.5% (need contingency plans)
                
                **Investment Decisions:**
                - **Cybersecurity budget:** Should exceed expected losses
                - **Insurance coverage:** Cover tail risk beyond normal budget
                - **Business continuity:** Plan for multiple simultaneous attacks
                """)

            with poisson_apps[3]:
                st.markdown("""
                **Market-Moving News Events:**
                
                **Fed Announcements, Earnings Surprises, Geopolitical Events**
                
                **Trading Strategy Applications:**
                - **Event-driven strategies:** Model frequency of opportunities
                - **Risk management:** Prepare for event clusters
                - **Market timing:** Understand base rates of major news
                
                **Key Insight:** Events may seem random day-to-day, but follow predictable patterns over longer periods. Poisson helps quantify this paradox.
                """)
    
        elif dist_choice == "Uniform (Equal Chances)":
            st.markdown("##### 📏 Uniform Distribution: When All Outcomes Are Equally Likely")
            
            st.markdown("""
            **The Distribution of Pure Uncertainty:**
            
            In finance, uniform distributions represent situations where you truly have no information to favor one outcome over another. This might seem rare, but it's more common than you think - especially in emerging markets, new financial instruments, or completely random processes.
            
            **When to Use Uniform in Finance:**
            - **Complete ignorance:** No historical data or fundamental basis
            - **Random processes:** Monte Carlo simulation starting points
            - **Fair allocation:** Equal probability assignment
            - **Worst-case modeling:** Maximum entropy assumption
            """)

            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("""
                <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                    <h4 style="color: #4a90e2;">📏 Uniform Parameters</h4>
                    <p><strong>a:</strong> Minimum possible value</p>
                    <p><strong>b:</strong> Maximum possible value</p>
                    <p><strong>Mean:</strong> (a + b) / 2</p>
                    <p><strong>Variance:</strong> (b - a)² / 12</p>
                    <p><strong>Key property:</strong> Every value equally likely</p>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("**🎛️ Range Parameters:**")
                min_val = st.slider("Minimum value (%):", -50.0, 25.0, -10.0, 1.0, key="uniform_min")
                max_val = st.slider("Maximum value (%):", min_val + 5.0, 100.0, 30.0, 1.0, key="uniform_max")
                
                mean_uniform = (min_val + max_val) / 2
                variance_uniform = ((max_val - min_val) ** 2) / 12
                std_uniform = np.sqrt(variance_uniform)
                
                st.markdown(f"""
                **📊 Distribution Properties:**
                - **Mean return:** {mean_uniform:.1f}%
                - **Standard deviation:** {std_uniform:.1f}%
                - **Range width:** {max_val - min_val:.1f}%
                - **Prob of loss:** {max(0, min(-min_val/(max_val-min_val), 1)):.1%} if includes negatives
                """)

            with col2:
                # Generate uniform distribution
                x = np.linspace(min_val - 5, max_val + 5, 1000)
                y = np.where((x >= min_val) & (x <= max_val), 1/(max_val - min_val), 0)
        
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Uniform Distribution', 
                                        line=dict(color='#4a90e2', width=3), fill='tozeroy'))
                
                # Add mean line
                fig.add_vline(x=mean_uniform, line_dash="dash", line_color="red", 
                              annotation_text=f"Mean: {mean_uniform:.1f}%")
                              
                fig.update_layout(title=f"Uniform Distribution [{min_val:.1f}%, {max_val:.1f}%]",
                                 xaxis_title="Return (%)", yaxis_title="Probability Density", height=400)
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("##### 💼 Uniform Distribution in Finance Practice")

            uniform_apps = st.tabs(["🎲 Monte Carlo", "🌍 Emerging Markets", "💱 New Instruments", "⚖️ Fair Allocation"])

            with uniform_apps[0]:
                st.markdown("""
                **Monte Carlo Simulation Starting Points:**
                
                **Random Number Generation:** Foundation of financial modeling
                - **Portfolio simulation:** Start with uniform random numbers, transform to needed distribution
                - **Option pricing:** Uniform random walks transformed to stock price paths
                - **Risk scenario generation:** Equal probability baseline for stress testing
                
                **Practical Example:**
                ```
                1. Generate uniform random number between 0 and 1
                2. Transform using inverse normal: uniform → standard normal
                3. Scale and shift: standard normal → stock return distribution
                4. Repeat thousands of times for Monte Carlo paths
                ```
                """)

            with uniform_apps[1]:
                st.markdown("""
                **Emerging Market Modeling:**
                
                **Limited Historical Data:** When you don't have reliable statistics
                - **New IPOs:** No trading history to establish return patterns
                - **Frontier markets:** Sparse, unreliable data
                - **Regime changes:** Post-revolution, new regulatory environment
                
                **Conservative Approach:**
                - **Assumption:** Without strong evidence, assume equal probability across reasonable range
                - **Example:** New cryptocurrency - could range from -80% to +200% annually
                - **Uniform model:** Equal likelihood across this range until data accumulates
                """)

            with uniform_apps[2]:
                st.markdown("""
                **New Financial Instruments:**
                
                **Novel Derivatives or Structured Products:**
                - **No precedent:** First-time issuance, no historical performance
                - **Complex interactions:** Multiple underlying factors with unknown correlations
                - **Regulatory uncertainty:** New rules could dramatically affect value
                
                **Risk Management Approach:**
                - **Scenario analysis:** Uniform distribution across plausible outcomes
                - **Maximum entropy:** Uniform represents "least assumptions" baseline
                - **Update as data arrives:** Replace uniform with more specific distributions
                """)

            with uniform_apps[3]:
                st.markdown("""
                **Fair Allocation Systems:**
                
                **Equal Probability Assignments:**
                - **IPO allocations:** Fair distribution among qualified investors
                - **Trading algorithm:** Equal probability of execution across time intervals
                - **Portfolio rebalancing:** Uniform timing to avoid market timing bias
                
                **Regulatory Applications:**
                - **Audit sampling:** Equal probability selection of transactions
                - **Stress testing:** Uniform sampling across risk scenarios
                - **Compliance monitoring:** Random, uniform selection of trades for review
                """)

        st.success("""
        **🧠 Key Takeaways from Probability Distributions:**
        
        1. **Distribution Selection:** Choose based on the underlying process, not just convenience
        2. **Parameter Estimation:** Use historical data but adjust for changing conditions
        3. **Model Limitations:** All models are wrong, but some are useful - understand the assumptions
        4. **Risk vs Return:** Distributions show the full risk-return profile, not just averages  
        5. **Tail Events:** Pay special attention to extreme outcomes - they matter most in finance
        6. **Dynamic Updating:** Distributions change with market conditions - update regularly
        
        **🎯 Finance Application:** Whether pricing derivatives, managing portfolios, or assessing risk, the right distribution provides the foundation for quantitative decision-making.
        """)

    with tabs[3]:
        st.markdown("#### 🎮 Monte Carlo Simulations: Learning Through Experimentation")

        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); border-radius: 15px; padding: 1.2rem; margin: 0.8rem 0; border-left: 5px solid #4a90e2; backdrop-filter: blur(10px); box-shadow: 0 4px 16px rgba(0,0,0,0.1);">
            <h3 style="color: #4a90e2; font-size: 1.1rem; margin-bottom: 0.6rem;">🔗 From Distributions to Simulation</h3>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Distributions Foundation:</strong> You've learned how to model uncertainty with mathematical distributions.</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Simulation Bridge:</strong> Now we use those distributions to run thousands of "what-if" experiments and see what actually happens.</p>
            <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Key Shift:</strong> From theoretical probability to practical scenario analysis.</p>
        </div>
        """, unsafe_allow_html=True)
    
        st.markdown("##### 🎯 What is Monte Carlo Simulation? The Financial Modeler's Power Tool")
    
        st.markdown("""
        **When Mathematical Formulas Become Too Complex:**
    
        Imagine you're a portfolio manager trying to estimate the risk of a complex portfolio with 50 different stocks, each with different volatilities, correlations, and market exposures. The mathematical equations become impossibly complex.
        
        **Monte Carlo's Solution:** Instead of solving equations, run experiments!
        - Generate thousands of random market scenarios
        - See how your portfolio performs in each scenario
        - Analyze the distribution of outcomes
        
        **Named after:** The Monte Carlo casino in Monaco - because it relies on randomness, just like gambling!
        """)

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(74, 144, 226, 0.1); border-radius: 10px; padding: 1rem; margin: 0.8rem 0; border: 1px solid rgba(74, 144, 226, 0.3);">
                <h4 style="color: #4a90e2;">⚡ How Monte Carlo Works</h4>
                <p><strong>1. Define the Model:</strong> What factors affect your outcome?</p>
                <p><strong>2. Assign Distributions:</strong> What's the uncertainty in each factor?</p>
                <p><strong>3. Run Simulations:</strong> Generate thousands of random scenarios</p>
                <p><strong>4. Analyze Results:</strong> Look at the distribution of outcomes</p>
                <p><strong>5. Make Decisions:</strong> Use insights for risk management</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **🏦 Why Finance Loves Monte Carlo:**
            
            **Complex Dependencies:** Markets have intricate relationships that are hard to model mathematically
            
            **Risk Assessment:** See full spectrum of possible outcomes, not just averages
            
            **Regulatory Requirements:** Banks use Monte Carlo for stress testing and capital requirements
            
            **Client Communication:** Visual results are easier to explain than mathematical formulas
            """)

        st.markdown("##### 🔍 The Law of Large Numbers in Action")

        st.markdown("""
        **The Mathematical Foundation:**
        
        Monte Carlo simulations work because of the Law of Large Numbers: as we run more simulations, our results converge to the true theoretical answer. This is why we typically run thousands or millions of simulations.
        
        **Key Insight:** Each individual simulation might be wildly different, but the average of many simulations reveals the true pattern.
        """)

        # Interactive demonstration of Law of Large Numbers
        st.markdown("##### 🎲 Interactive Demo: Convergence with Sample Size")

        demo_choice = st.selectbox("Choose demonstration:", ["Coin Flip Convergence", "Portfolio Return Accuracy"])

        if demo_choice == "Coin Flip Convergence":
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("**🪙 Fair Coin Demonstration:**")
                max_flips = st.slider("Number of coin flips:", 10, 10000, 1000, 10)
                
                # Simulate coin flips
                np.random.seed(42)
                flips = np.random.choice([0, 1], max_flips)  # 0=tails, 1=heads
                cumulative_avg = np.cumsum(flips) / np.arange(1, max_flips + 1)
                
                st.write(f"**After {max_flips} flips:**")
                st.write(f"- Heads percentage: {cumulative_avg[-1]:.3f}")
                st.write(f"- Theoretical: 0.500")
                st.write(f"- Error: {abs(cumulative_avg[-1] - 0.5):.3f}")
                
            with col2:
                # Plot convergence
                x_vals = np.arange(1, max_flips + 1)
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_vals, y=cumulative_avg, mode='lines', 
                                        name='Running Average', line=dict(color='#4a90e2')))
                fig.add_hline(y=0.5, line_dash="dash", line_color="red", 
                              annotation_text="True Probability = 0.5")
                fig.update_layout(title="Convergence to True Probability",
                                 xaxis_title="Number of Flips", yaxis_title="Proportion of Heads", height=300)
                st.plotly_chart(fig, use_container_width=True)
        
        else:
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("**📊 Portfolio Return Estimation:**")
                true_return = 0.08  # 8% true expected return
                true_volatility = 0.15  # 15% volatility
                
                sample_sizes = [10, 50, 100, 500, 1000, 5000]
                estimates = []
                errors = []
                
                np.random.seed(42)
                for n in sample_sizes:
                    returns = np.random.normal(true_return, true_volatility, n)
                    estimate = np.mean(returns)
                    estimates.append(estimate)
                    errors.append(abs(estimate - true_return))
                
                results_df = pd.DataFrame({
                    'Sample Size': sample_sizes,
                    'Estimated Return': [f"{est:.3f}" for est in estimates],
                    'Error': [f"{err:.3f}" for err in errors]
                })
                st.dataframe(results_df, use_container_width=True, hide_index=True)
                
            with col2:
                # Plot estimation accuracy
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=sample_sizes, y=estimates, mode='markers+lines',
                                        name='Estimates', marker=dict(size=8, color='#4a90e2')))
                fig.add_hline(y=true_return, line_dash="dash", line_color="red",
                              annotation_text=f"True Return = {true_return}")
                fig.update_layout(title="Estimation Accuracy vs Sample Size",
                                 xaxis_title="Sample Size", yaxis_title="Estimated Return", height=300)
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        # Main Monte Carlo Stock Simulation
        st.markdown("##### 📈 Interactive Monte Carlo: Stock Price Modeling")
        
        st.markdown("""
        **The Random Walk Model:**
        
        Stock prices follow a "random walk" - each day's return is a random draw from a normal distribution. This might seem overly simple, but it captures key market behaviors:
        - **Drift:** Average tendency (positive for growing markets)
        - **Volatility:** Daily fluctuations around the trend
        - **Compounding:** Returns multiply over time (geometric, not arithmetic)
        """)
    
        col1, col2 = st.columns([1, 1])
    
        with col1:
            st.markdown("**🎛️ Simulation Parameters:**")
            initial_price = st.number_input("Initial stock price ($):", 50, 200, 100)
            daily_return = st.slider("Average daily return (%):", -1.0, 1.0, 0.05, 0.01)
            volatility = st.slider("Daily volatility (%):", 0.5, 5.0, 1.5, 0.1)
            days = st.slider("Investment horizon (days):", 30, 365, 252)  # 252 = 1 trading year
            simulations = st.selectbox("Number of simulations:", [100, 500, 1000, 5000, 10000], index=2)
            
            # Convert to annual terms for display
            annual_return = (1 + daily_return/100) ** 252 - 1
            annual_volatility = volatility/100 * np.sqrt(252)
            
            st.markdown(f"""
            **📊 Annualized Metrics:**
            - **Expected Annual Return:** {annual_return:.1%}
            - **Annual Volatility:** {annual_volatility:.1%}
            - **Sharpe Ratio:** {annual_return/annual_volatility:.2f}
            """)
    
        with col2:
            # Run simulation
            np.random.seed(42)
            final_prices = []
            all_paths = []
    
            for i in range(simulations):
                price = initial_price
                path = [price]
                for day in range(days):
                    daily_change = np.random.normal(daily_return/100, volatility/100)
                    price = price * (1 + daily_change)
                    path.append(price)
                final_prices.append(price)
                if i < 100:  # Store first 100 paths for visualization
                    all_paths.append(path)
    
            final_prices = np.array(final_prices)
            
            # Calculate key statistics
            avg_final = np.mean(final_prices)
            median_final = np.median(final_prices)
            prob_profit = np.mean(final_prices > initial_price)
            prob_loss_20 = np.mean(final_prices < initial_price * 0.8)
            percentile_5 = np.percentile(final_prices, 5)
            percentile_95 = np.percentile(final_prices, 95)
            
            st.markdown("**📈 Simulation Results:**")
            col2a, col2b = st.columns(2)
            with col2a:
                st.metric("Average Price", f"${avg_final:.2f}")
                st.metric("Median Price", f"${median_final:.2f}")
            with col2b:
                st.metric("Profit Probability", f"{prob_profit:.1%}")
                st.metric("20%+ Loss Risk", f"{prob_loss_20:.1%}")
            
            st.write(f"**90% Confidence Range:** ${percentile_5:.2f} - ${percentile_95:.2f}")

        # Visualization
        st.markdown("##### 📊 Simulation Results Analysis")

        viz_tabs = st.tabs(["📈 Price Paths", "📊 Final Distribution", "⚠️ Risk Analysis"])

        with viz_tabs[0]:
            # Plot sample paths
            fig = go.Figure()
            
            x_days = list(range(days + 1))
            
            # Plot first 20 paths in light blue
            for i, path in enumerate(all_paths[:20]):
                fig.add_trace(go.Scatter(x=x_days, y=path, mode='lines', 
                                        line=dict(color='lightblue', width=1),
                                        showlegend=False, hoverinfo='skip'))
            
            # Plot mean path
            mean_path = [initial_price]
            price = initial_price
            for day in range(days):
                price = price * (1 + daily_return/100)
                mean_path.append(price)
            
            fig.add_trace(go.Scatter(x=x_days, y=mean_path, mode='lines',
                                    line=dict(color='red', width=3, dash='dash'),
                                    name='Expected Path'))
            
            fig.add_hline(y=initial_price, line_dash="dot", line_color="green",
                          annotation_text="Initial Price")
            
            fig.update_layout(title=f"Sample Price Paths ({len(all_paths)} of {simulations:,} simulations)",
                             xaxis_title="Days", yaxis_title="Stock Price ($)", height=400)
            st.plotly_chart(fig, use_container_width=True)

        with viz_tabs[1]:
            # Histogram of final prices
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=final_prices, nbinsx=50, marker_color='#4a90e2',
                                      name='Final Prices', opacity=0.7))
            fig.add_vline(x=initial_price, line_dash="dash", line_color="green", 
                          annotation_text="Initial Price")
            fig.add_vline(x=avg_final, line_dash="dash", line_color="red",
                          annotation_text=f"Mean: ${avg_final:.0f}")
            fig.add_vline(x=median_final, line_dash="dot", line_color="orange",
                          annotation_text=f"Median: ${median_final:.0f}")
            
            fig.update_layout(title=f"Distribution of Final Prices ({simulations:,} simulations)",
                             xaxis_title="Final Price ($)", yaxis_title="Frequency", height=400)
            st.plotly_chart(fig, use_container_width=True)

        with viz_tabs[2]:
            # Risk analysis
            returns = (final_prices - initial_price) / initial_price
            
            col3a, col3b = st.columns([1, 1])
            
            with col3a:
                st.markdown("**🎯 Risk Metrics:**")
                
                # Value at Risk calculations
                var_95 = np.percentile(returns, 5) * initial_price
                var_99 = np.percentile(returns, 1) * initial_price
                
                risk_metrics_data = {
                    "Metric": ["5% VaR (95% confidence)", "1% VaR (99% confidence)", "Maximum Loss", "Standard Deviation"],
                    "Value": [f"${var_95:.2f}", f"${var_99:.2f}", f"${np.min(final_prices) - initial_price:.2f}", f"${np.std(final_prices):.2f}"],
                    "Interpretation": [
                        "5% chance of losing more than this",
                        "1% chance of losing more than this", 
                        "Worst case in simulation",
                        "Typical deviation from mean"
                    ]
                }
                
                risk_df = pd.DataFrame(risk_metrics_data)
                st.dataframe(risk_df, use_container_width=True, hide_index=True)
                
            with col3b:
                # Risk-return scatter
                fig = go.Figure()
                fig.add_trace(go.Histogram(x=returns*100, nbinsx=30, marker_color='#4a90e2',
                                          name='Return Distribution'))
                fig.add_vline(x=0, line_dash="dash", line_color="black", 
                              annotation_text="Break-even")
                
                fig.update_layout(title="Return Distribution (%)",
                                 xaxis_title="Return (%)", yaxis_title="Frequency", height=300)
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("##### 💼 Monte Carlo in Finance Practice")

        applications_tabs = st.tabs(["🏦 Risk Management", "💰 Option Pricing", "📊 Portfolio Optimization", "🎯 Strategic Planning"])

        with applications_tabs[0]:
            st.markdown("""
            **Risk Management Applications:**
            
            **Value at Risk (VaR):**
            - Simulate portfolio returns under various market conditions
            - Calculate probability of large losses
            - Set appropriate risk limits and capital reserves
            
            **Stress Testing:**
            - Model extreme market scenarios (2008 financial crisis, COVID-19)
            - Test portfolio resilience under adverse conditions
            - Required by banking regulators (Basel III, CCAR)
            
            **Example:** A bank runs 10,000 Monte Carlo simulations to estimate potential credit losses under economic downturn scenarios.
            """)

        with applications_tabs[1]:
            st.markdown("""
            **Option Pricing Models:**
            
            **Black-Scholes Limitations:**
            - Assumes constant volatility and interest rates
            - Doesn't handle complex payoffs or early exercise
            
            **Monte Carlo Advantages:**
            - Can model changing volatility (stochastic volatility)
            - Handles exotic options with complex payoffs
            - Incorporates multiple risk factors simultaneously
            
            **Process:**
            1. Simulate thousands of stock price paths
            2. Calculate option payoff for each path
            3. Discount back to present value
            4. Average across all simulations
            """)

        with applications_tabs[2]:
            st.markdown("""
            **Portfolio Optimization:**
            
            **Beyond Mean-Variance:**
            - Traditional optimization assumes normal returns
            - Monte Carlo captures fat tails and skewness
            - Models correlation breakdowns during crises
            
            **Dynamic Rebalancing:**
            - Simulate portfolio performance over time
            - Test different rebalancing frequencies
            - Account for transaction costs and market impact
            
            **Asset-Liability Matching:**
            - Model pension fund obligations
            - Simulate asset returns and liability growth
            - Optimize funding ratios across scenarios
            """)

        with applications_tabs[3]:
            st.markdown("""
            **Strategic Business Planning:**
            
            **Revenue Forecasting:**
            - Model uncertainty in customer demand, pricing, competition
            - Simulate business scenarios with correlated risks
            - Set realistic targets and contingency plans
            
            **Capital Budgeting:**
            - Evaluate project NPVs under uncertainty
            - Model dependencies between projects
            - Optimize capital allocation across business units
            
            **Regulatory Capital:**
            - Banks use Monte Carlo for economic capital calculations
            - Insurance companies model catastrophic losses
            - Energy companies simulate commodity price risks
            """)

        st.success("""
        **🧠 Key Takeaways from Monte Carlo Simulation:**
        
        1. **When to Use:** Complex problems with multiple uncertain variables
        2. **Law of Large Numbers:** More simulations = more accurate results
        3. **Visualization Power:** Shows full spectrum of outcomes, not just averages
        4. **Risk Quantification:** Estimates tail risks and extreme scenarios
        5. **Business Communication:** Results are intuitive and easy to explain
        6. **Regulatory Compliance:** Required for banking stress tests and capital calculations
        
        **🎯 Finance Application:** Monte Carlo bridges the gap between theoretical models and practical risk management, providing insights that analytical solutions cannot capture.
        """)

    with tabs[4]:
        st.markdown("#### 💼 Business Applications: Probability in Action")
    
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(74,144,226,0.1) 0%, rgba(135,206,235,0.05) 100%); border-radius: 15px; padding: 1.5rem; border-left: 5px solid #4a90e2;">
            <h3 style="color: #2a5298; font-size: 1.2rem;">From Theory to Practice: Making Better Business Decisions</h3>
            <p style="font-size: 0.95rem; line-height: 1.6;">
                Every business decision involves uncertainty. Probability transforms gut feelings into quantified risks, 
                enabling data-driven choices that balance opportunity and risk. Here we'll explore four critical business 
                scenarios where probability drives million-dollar decisions daily.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### 📊 The Decision-Making Framework
        
        **How Probability Transforms Business Decisions:**
        
        1. **🎯 Quantify Uncertainty:** Convert "might happen" into specific probabilities
        2. **💰 Calculate Expected Value:** Probability × Impact = Expected outcome
        3. **📈 Model Scenarios:** Run simulations to understand the range of possibilities
        4. **⚖️ Risk vs Reward:** Make informed trade-offs based on probability distributions
        5. **🔄 Update Beliefs:** Use Bayes' theorem to refine predictions with new data
        
        **The Core Principle:** *Better probability estimates lead to better business outcomes*
        """)
    
        # Business scenario selector
        scenario = st.selectbox("Choose a business scenario:", 
                               ["Marketing Campaign Planning", "Inventory Management", 
                                "Risk Assessment", "Customer Churn Prediction"])
    
        if scenario == "Marketing Campaign Planning":
            st.markdown("##### 📧 Email Marketing Campaign ROI Analysis")
            
            st.markdown("""
            <div style="background: rgba(135,206,235,0.1); border-radius: 10px; padding: 1rem; margin: 1rem 0;">
                <h4 style="color: #2a5298; font-size: 1rem;">The Marketing Funnel Probability Challenge</h4>
                <p style="font-size: 0.9rem;">
                    Marketing campaigns are probability chains: each step (open → click → convert) has its own probability, 
                    and the final outcome depends on the multiplication of these probabilities. Understanding this cascade 
                    helps optimize where to invest marketing resources.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("""
            **🎯 The Funnel Mathematics:**
            - **Compound Probability:** P(conversion) = P(open) × P(click|open) × P(convert|click)
            - **Expected Value:** E[Revenue] = List Size × Compound Probability × Revenue per Conversion
            - **Variance Impact:** Each stage adds uncertainty, widening the outcome distribution
            """)
        
            col1, col2 = st.columns(2)
        
            with col1:
                email_list_size = st.number_input("Email list size:", 1000, 100000, 10000)
                open_rate = st.slider("Expected open rate (%):", 10.0, 40.0, 20.0, 1.0)
                click_rate = st.slider("Click-through rate (%):", 1.0, 10.0, 3.0, 0.5)
                conversion_rate = st.slider("Conversion rate (%):", 0.5, 5.0, 1.5, 0.1)
                revenue_per_conversion = st.number_input("Average revenue per conversion ($):", 10, 1000, 50)
        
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
            st.plotly_chart(fig, use_container_width=True)
        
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
            
            st.markdown("""
            ### 📈 Understanding Campaign Uncertainty
            
            **Why the Wide Distribution?**
            
            The revenue distribution shows significant spread because marketing involves **multiplicative uncertainty**:
            - Each funnel stage (open, click, convert) has its own variability
            - These uncertainties compound: a 10% variation at each stage creates much larger final variation
            - Real campaigns often show even more variation due to factors like timing, content quality, and audience segmentation
            
            **💡 Strategic Insights:**
            
            1. **Expected Value ≠ Most Likely Outcome:** The mean can be misleading; consider the full distribution
            2. **Risk Management:** The 10th percentile shows your downside risk - budget accordingly
            3. **Optimization Focus:** Improving early funnel stages (open rates) has multiplicative benefits
            4. **Portfolio Approach:** Run multiple smaller campaigns to reduce variance through diversification
            
            **🎯 Decision Framework:**
            - If 10th percentile > campaign cost → Low risk, proceed confidently
            - If only expected value > cost → Moderate risk, consider testing smaller first
            - If 90th percentile barely covers cost → High risk, redesign campaign
            """)
    
        elif scenario == "Inventory Management":
            st.markdown("##### 📦 Inventory Optimization: The Newsvendor Problem")
            
            st.markdown("""
            <div style="background: rgba(135,206,235,0.1); border-radius: 10px; padding: 1rem; margin: 1rem 0;">
                <h4 style="color: #2a5298; font-size: 1rem;">The Classic Operations Research Challenge</h4>
                <p style="font-size: 0.9rem;">
                    The newsvendor problem is the foundation of inventory management: How much should you stock when demand 
                    is uncertain? Too much inventory ties up capital and incurs holding costs. Too little means lost sales 
                    and unhappy customers. Probability theory provides the optimal solution.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("""
            **📊 The Economic Trade-off:**
            - **Overage Cost (Co):** Cost of excess inventory = Purchase cost - Salvage value + Holding cost
            - **Underage Cost (Cu):** Cost of stockout = Lost profit + Customer dissatisfaction cost
            - **Critical Ratio:** Optimal service level = Cu / (Cu + Co)
            - **Safety Stock:** Buffer inventory = Z-score × √(Lead Time) × Demand Std Dev
            """)
        
            col1, col2 = st.columns(2)
        
            with col1:
                avg_daily_demand = st.number_input("Average daily demand:", 10, 200, 50)
                demand_std = st.slider("Demand variability (std dev):", 5, 50, 15)
                lead_time = st.slider("Supplier lead time (days):", 1, 14, 7)
                unit_cost = st.number_input("Cost per unit ($):", 1, 100, 10)
                holding_cost_rate = st.slider("Daily holding cost (% of unit cost):", 0.1, 2.0, 0.5, 0.1)
                stockout_cost = st.number_input("Cost per stockout unit ($):", 5, 500, 50)
        
            # Calculate reorder point with uncertainty
            lead_time_demand = avg_daily_demand * lead_time
            lead_time_demand_std = demand_std * np.sqrt(lead_time)
        
            # Safety stock for different service levels
            from scipy.stats import norm
            service_levels = [0.90, 0.95, 0.99]
            safety_stocks = {}
            reorder_points = {}
        
            for service_level in service_levels:
                z_score = norm.ppf(service_level)
                safety_stock = z_score * lead_time_demand_std
                reorder_point = lead_time_demand + safety_stock
                safety_stocks[service_level] = safety_stock
                reorder_points[service_level] = reorder_point
        
            with col2:
                st.markdown("**Inventory Policy Recommendations:**")
                for service_level in service_levels:
                    col2a, col2b = st.columns(2)
                    with col2a:
                        st.metric(f"{service_level:.0%} Service Level", f"")
                    with col2b:
                        st.write(f"Reorder at: {reorder_points[service_level]:.0f} units")
                        st.write(f"Safety stock: {safety_stocks[service_level]:.0f} units")
        
            # Simulate different policies
            st.markdown("**📊 Policy Comparison Analysis**")
        
            np.random.seed(42)
            days_to_simulate = 365
            policies_comparison = []
        
            for service_level in service_levels:
                reorder_point = reorder_points[service_level]
                safety_stock = safety_stocks[service_level]
            
                total_holding_cost = 0
                total_stockout_cost = 0
                stockouts = 0
                inventory_level = reorder_point + 50  # Start with some inventory
            
                for day in range(days_to_simulate):
                    # Generate daily demand
                    daily_demand = max(0, np.random.normal(avg_daily_demand, demand_std))
                
                    # Check for stockout
                    if inventory_level < daily_demand:
                        stockout_amount = daily_demand - inventory_level
                        total_stockout_cost += stockout_amount * stockout_cost
                        stockouts += 1
                        inventory_level = 0
                    else:
                        inventory_level -= daily_demand
                
                    # Holding cost
                    total_holding_cost += inventory_level * unit_cost * (holding_cost_rate / 100)
                
                    # Reorder logic
                    if inventory_level <= reorder_point:
                        order_quantity = avg_daily_demand * lead_time + safety_stock
                        inventory_level += order_quantity
            
                total_cost = total_holding_cost + total_stockout_cost
                stockout_rate = stockouts / days_to_simulate
            
                policies_comparison.append({
                    'Service Level': f"{service_level:.0%}",
                    'Total Cost': total_cost,
                    'Holding Cost': total_holding_cost,
                    'Stockout Cost': total_stockout_cost,
                    'Stockout Rate': stockout_rate,
                    'Safety Stock': safety_stock
                })
        
            comparison_df = pd.DataFrame(policies_comparison)
            st.dataframe(comparison_df.round(2), use_container_width=True)
        
            # Optimal policy recommendation
            optimal_idx = comparison_df['Total Cost'].idxmin()
            optimal_policy = comparison_df.iloc[optimal_idx]
        
            st.success(f"""
            **🎯 Recommended Policy:** {optimal_policy['Service Level']} service level
            - **Total Annual Cost:** ${optimal_policy['Total Cost']:,.0f}
            - **Expected Stockout Rate:** {optimal_policy['Stockout Rate']:.1%}
            - **Safety Stock Required:** {optimal_policy['Safety Stock']:.0f} units
            """)
            
            st.markdown("""
            ### 📊 The Mathematics Behind Inventory Decisions
            
            **Understanding Service Levels:**
            
            The service level represents the probability of not stocking out during a replenishment cycle:
            - **90% Service Level:** Accept stockouts 10% of the time for lower costs
            - **95% Service Level:** Balance between service and cost (most common choice)
            - **99% Service Level:** Premium service but requires significant safety stock
            
            **🔍 Key Insights from the Simulation:**
            
            1. **Non-Linear Cost Curve:** Moving from 95% to 99% service often doubles safety stock for minimal benefit
            2. **Lead Time Impact:** Uncertainty grows with √(Lead Time), so reducing supplier lead time is powerful
            3. **Demand Variability:** High variability (coefficient of variation > 0.5) makes traditional models less reliable
            4. **Cost Structure Matters:** If stockout costs >> holding costs, higher service levels become optimal
            
            **💡 Advanced Strategies:**
            
            - **ABC Analysis:** Apply different service levels to different product categories
            - **Dynamic Safety Stock:** Adjust based on seasonality and demand patterns
            - **Pooling Risk:** Centralize inventory to reduce total safety stock needs
            - **Postponement:** Delay customization to reduce forecast uncertainty
            
            **🎯 Real-World Application:**
            This model underlies inventory systems at Amazon, Walmart, and every major retailer. 
            The difference between 94% and 95% service level can mean millions in working capital.
            """)
        
        elif scenario == "Customer Churn Prediction":
            st.markdown("##### 🔄 Customer Lifetime Value & Churn Prevention")
            
            st.markdown("""
            <div style="background: rgba(135,206,235,0.1); border-radius: 10px; padding: 1rem; margin: 1rem 0;">
                <h4 style="color: #2a5298; font-size: 1rem;">The Retention Economics Challenge</h4>
                <p style="font-size: 0.9rem;">
                    Acquiring a new customer costs 5-25x more than retaining an existing one. Yet not all customers are worth 
                    saving. Probability models help identify who will churn, calculate their lifetime value, and determine 
                    when retention investments have positive ROI.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("""
            **💰 The CLV-CAC Framework:**
            - **Customer Lifetime Value (CLV):** Expected revenue × Average lifetime × Profit margin
            - **Churn Probability:** Likelihood of customer leaving within timeframe
            - **Retention ROI:** (Saved CLV × Success Rate - Campaign Cost) / Campaign Cost
            - **Segmentation Strategy:** Different intervention strategies for different risk/value segments
            """)
        
            col1, col2 = st.columns(2)
        
            with col1:
                st.markdown("**Customer Characteristics:**")
                months_subscribed = st.slider("Months as customer:", 1, 60, 12)
                support_tickets = st.slider("Support tickets (last 3 months):", 0, 20, 2)
                feature_usage = st.slider("Feature usage score (1-10):", 1, 10, 6)
                payment_delays = st.slider("Late payments (last year):", 0, 12, 1)
                competitor_interactions = st.slider("Competitor research activity:", 0, 10, 2)
            
                st.markdown("**Business Parameters:**")
                monthly_revenue = st.number_input("Monthly revenue per customer ($):", 10, 1000, 100)
                customer_lifetime_months = st.slider("Average customer lifetime (months):", 6, 60, 24)
                retention_campaign_cost = st.number_input("Cost of retention campaign ($):", 10, 500, 50)
                campaign_success_rate = st.slider("Campaign success rate:", 0.1, 0.8, 0.4, 0.05)
        
            # Simplified churn probability model (in reality, use ML)
            churn_factors = {
                'tenure': max(0, (12 - months_subscribed) / 12 * 0.3),  # New customers more likely to churn
                'support': min(support_tickets / 10 * 0.25, 0.25),  # More tickets = higher churn risk
                'usage': max(0, (6 - feature_usage) / 6 * 0.2),  # Low usage = higher churn
                'payment': payment_delays / 12 * 0.15,  # Payment issues = higher churn
                'competition': competitor_interactions / 10 * 0.1  # Competitor interest = higher churn
            }
        
            base_churn_rate = 0.05  # 5% monthly base rate
            churn_probability = min(0.95, base_churn_rate + sum(churn_factors.values()))
        
            # Calculate intervention value
            customer_lifetime_value = monthly_revenue * customer_lifetime_months
            expected_loss_without_intervention = churn_probability * customer_lifetime_value
            expected_loss_with_intervention = (churn_probability * (1 - campaign_success_rate)) * customer_lifetime_value
            intervention_value = expected_loss_without_intervention - expected_loss_with_intervention - retention_campaign_cost
        
            with col2:
                st.markdown("**Churn Risk Assessment:**")
                st.metric("Churn Probability", f"{churn_probability:.1%}")
            
                if churn_probability > 0.3:
                    st.error("🚨 High Risk - Immediate attention needed")
                elif churn_probability > 0.15:
                    st.warning("⚠️ Medium Risk - Monitor closely")
                else:
                    st.success("✅ Low Risk - Standard monitoring")
            
                st.markdown("**Financial Impact:**")
                st.metric("Customer Lifetime Value", f"${customer_lifetime_value:,.0f}")
                st.metric("Expected Loss (No Action)", f"${expected_loss_without_intervention:,.0f}")
                st.metric("Net Intervention Value", f"${intervention_value:,.0f}")
            
                if intervention_value > 0:
                    st.success(f"✅ **Recommend Intervention** - ROI: {(intervention_value/retention_campaign_cost)*100:.0f}%")
                else:
                    st.warning("⚠️ **No Intervention** - Cost exceeds expected benefit")
        
            # Risk factor breakdown
            st.markdown("**📊 Risk Factor Contribution:**")
            factor_names = ['Tenure Risk', 'Support Issues', 'Low Usage', 'Payment Issues', 'Competitor Interest']
            factor_values = list(churn_factors.values())
        
            fig = go.Figure()
            fig.add_trace(go.Bar(x=factor_names, y=factor_values, marker_color='#4a90e2'))
            fig.update_layout(title="Churn Risk Factors", yaxis_title="Risk Contribution", height=300)
            st.plotly_chart(fig, use_container_width=True)
        
            st.info("""
            **💡 Retention Strategy:** Focus on the highest contributing risk factors. For this customer, 
            consider targeted interventions based on their specific risk profile.
            """)
            
            st.markdown("""
            ### 🎯 Advanced Churn Prediction & Prevention
            
            **The Probability Model Behind Churn:**
            
            Real churn models use logistic regression or machine learning, but the principles remain:
            1. **Feature Engineering:** Convert behaviors into predictive signals
            2. **Probability Calibration:** Ensure predicted probabilities match actual churn rates
            3. **Threshold Optimization:** Balance false positives (unnecessary interventions) vs false negatives (missed churns)
            
            **📊 Customer Segmentation Matrix:**
            
            | Churn Risk | Customer Value | Strategy | Example Action |
            |------------|---------------|----------|----------------|
            | High | High | **Urgent Intervention** | Personal account manager, significant discounts |
            | High | Low | **Automated Touchpoint** | Email campaigns, self-service resources |
            | Low | High | **Proactive Engagement** | Loyalty programs, exclusive features |
            | Low | Low | **Monitor Only** | Standard communications |
            
            **💡 Key Business Insights:**
            
            1. **Early Warning Signs:** Support tickets + low usage = 85% churn probability
            2. **Intervention Timing:** Month 2-3 is critical for new customers (highest churn rate)
            3. **Success Factors:** Personalized interventions have 3x higher success than generic offers
            4. **ROI Reality:** Only ~30% of at-risk customers are worth saving based on CLV
            
            **🔄 The Feedback Loop:**
            - Track intervention success rates to refine probability estimates (Bayesian updating)
            - A/B test different retention strategies to optimize campaign success rates
            - Use survival analysis to model time-to-churn distributions
            
            **📈 Netflix Case Study:**
            Netflix uses sophisticated churn models analyzing viewing patterns, search behavior, and device usage.
            A 1% improvement in retention = $500M+ in annual revenue. Their model considers:
            - Viewing frequency decline (strongest predictor)
            - Browse-to-watch ratio increase (looking but not finding content)
            - Customer service contacts (especially billing issues)
            - Competitive service trials (detected through viewing gaps)
            """)
        
        elif scenario == "Risk Assessment":
            st.markdown("##### ⚠️ Project Risk Analysis: Quantifying Success Probability")
            
            st.markdown("""
            <div style="background: rgba(135,206,235,0.1); border-radius: 10px; padding: 1rem; margin: 1rem 0;">
                <h4 style="color: #2a5298; font-size: 1rem;">The Venture Capital Probability Framework</h4>
                <p style="font-size: 0.9rem;">
                    Every project is a chain of dependent events that must all succeed. VCs use probability models to evaluate 
                    investments, knowing that 90% of startups fail. Understanding compound probabilities helps identify the 
                    weakest links and allocate resources effectively.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("""
            **🎲 The Multiplication Rule of Independent Events:**
            - **Overall Success:** P(success) = P(market) × P(tech) × P(funding) × P(competition)
            - **Weakest Link Principle:** The lowest probability factor dominates overall risk
            - **Risk Mitigation Value:** Improving the weakest factor yields highest ROI
            - **Portfolio Theory:** Diversification needed when individual success rates < 50%
            """)
        
            col1, col2 = st.columns(2)
        
            with col1:
                market_acceptance = st.slider("Market acceptance probability:", 0.3, 0.9, 0.7, 0.05)
                tech_success = st.slider("Technical development success:", 0.5, 0.95, 0.8, 0.05)
                funding_available = st.slider("Adequate funding probability:", 0.6, 0.99, 0.9, 0.01)
                competition_risk = st.slider("Competitor doesn't launch similar:", 0.4, 0.8, 0.6, 0.05)
        
            # Assume independence for simplicity
            overall_success = market_acceptance * tech_success * funding_available * competition_risk
        
            with col2:
                st.metric("Overall Success Probability:", f"{overall_success:.1%}")
            
                if overall_success > 0.5:
                    st.success("✅ High probability of success - proceed with confidence")
                elif overall_success > 0.3:
                    st.warning("⚠️ Moderate risk - consider mitigation strategies")
                else:
                    st.error("🚨 High risk - major concerns need addressing")
        
            # Risk factors breakdown
            st.markdown("**Risk Factor Analysis:**")
            factors = {
                "Market Acceptance": market_acceptance,
                "Technical Success": tech_success,
                "Funding": funding_available,
                "Competition": competition_risk
            }
        
            fig = go.Figure()
            fig.add_trace(go.Bar(x=list(factors.keys()), y=list(factors.values()),
                                marker_color='#4a90e2'))
            fig.update_layout(title="Individual Risk Factors", yaxis_title="Probability", height=300)
            st.plotly_chart(fig, use_container_width=True)
        
            st.info("""
            **💡 Risk Management Insight:** The weakest link determines overall success. 
            Focus improvement efforts on the factor with the lowest probability.
            """)
            
            st.markdown("""
            ### 🎯 Advanced Risk Assessment Strategies
            
            **Understanding Compound Probability:**
            
            When multiple independent events must all occur, probabilities multiply quickly toward zero:
            - 4 factors at 90% each = 0.9⁴ = 65.6% overall success
            - 4 factors at 80% each = 0.8⁴ = 40.9% overall success
            - 4 factors at 70% each = 0.7⁴ = 24.0% overall success
            
            **📊 Risk Mitigation Strategies:**
            
            1. **De-risking Sequentially:** Test cheapest/fastest assumptions first
               - Market validation before product development
               - MVP before full build
               - Pilot customers before scaling
            
            2. **Parallel Paths:** When success probability < 50%, pursue multiple approaches
               - A/B testing different solutions
               - Multiple supplier relationships
               - Diverse marketing channels
            
            3. **Risk Transfer:** Use financial instruments and partnerships
               - Insurance for catastrophic risks
               - Joint ventures to share market risk
               - Options and hedging for financial risks
            
            **💰 The VC Portfolio Model:**
            
            Venture capitalists expect 90% failure rates but seek 10x returns on winners:
            - **Portfolio Size:** Need 20+ investments for reliable returns (Law of Large Numbers)
            - **Power Law:** 1-2 investments drive 90% of returns
            - **Stage Gates:** Release funding based on risk reduction milestones
            
            **🔍 Real-World Application: SpaceX**
            
            SpaceX's approach to risk:
            1. **Vertical Integration:** Control more variables (increase individual probabilities)
            2. **Iterative Testing:** Fail fast and cheap (Starship development)
            3. **Redundancy:** Multiple engines, backup systems (improve reliability)
            4. **Portfolio Approach:** Multiple revenue streams (Starlink, launches, NASA contracts)
            
            Result: Transformed from 95% failure probability to 95% success rate
            
            **📈 Decision Framework:**
            
            | Overall Success Probability | Recommended Action |
            |---------------------------|-------------------|
            | > 70% | **Full commitment** - Execute with confidence |
            | 50-70% | **Cautious proceed** - Build in checkpoints |
            | 30-50% | **Limited investment** - Proof of concept only |
            | < 30% | **Pivot or kill** - Fundamental changes needed |
            
            **Key Takeaway:** Don't just calculate probability - actively manage and improve it through strategic choices.
            """)

    # Key Takeaways and Next Steps
    st.markdown("---")
    st.markdown("#### 🎯 Key Takeaways from Probability Basics")

    st.success("""
    **🧠 What You've Learned:**

    1. **Fundamental Concepts:** Probability rules, conditional probability, and basic calculations
    2. **Bayes' Theorem:** How to update beliefs with new evidence and avoid false positive traps
    3. **Distributions:** Normal, Binomial, Poisson, and Uniform distributions for modeling uncertainty
    4. **Monte Carlo Simulation:** Using random sampling to solve complex probabilistic problems
    5. **Business Applications:** Real-world scenarios from marketing campaigns to risk assessment

    **🔑 Core Insight:** Probability quantifies uncertainty and helps make better decisions under risk.
    """)

    # Bridge to next module
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(30,60,114,0.1) 0%, rgba(42,82,152,0.05) 100%); border-radius: 15px; padding: 1.2rem; margin: 0.8rem 0; border-left: 5px solid #4a90e2; backdrop-filter: blur(10px); box-shadow: 0 4px 16px rgba(0,0,0,0.1);">
        <h3 style="color: #4a90e2; font-size: 1.1rem; margin-bottom: 0.6rem;">➡️ Bridge to Inferential Statistics: From "What Might Happen?" to "What Can We Conclude?"</h3>
        <p style="font-size: 0.9rem; line-height: 1.5;"><strong>You've mastered uncertainty quantification.</strong> Probability helps you understand what might happen - there's a 23% chance of rain, a 95% confidence in test accuracy, a 40% risk of project failure.</p>
        <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Next challenge:</strong> But how do you make decisions from samples? If you survey 100 customers and find 65% satisfaction, what can you conclude about all customers? How do you test if a marketing campaign actually works?</p>
        <p style="font-size: 0.9rem; line-height: 1.5;"><strong>Inferential statistics</strong> takes your probability knowledge and applies it to real-world decision-making from limited data. It's the bridge from theoretical uncertainty to practical business conclusions.</p>
    </div>
    """, unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: rgba(255,255,255,0.05); border-radius: 15px;">
        <h4 style="color: #4a90e2; font-size: 1.1rem;">🎲 Probability Basics: Uncertainty Quantified</h4>
        <p style="font-size: 0.9rem; color: #87ceeb;">You've learned to measure and model uncertainty. Ready to make decisions from data?</p>
        <div style="margin-top: 10px; font-size: 1.2rem;">🌊 📊 🎯</div>
    </div>
    """, unsafe_allow_html=True)