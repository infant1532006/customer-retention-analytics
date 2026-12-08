
import sys
from pathlib import Path
from textwrap import dedent

# --------------------------------------------------
# 1. PROJECT PATH CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# --------------------------------------------------
# 2. IMPORTS
# --------------------------------------------------

import streamlit as st

from app.components.sidebar import render_sidebar

from src.data.preprocessing import load_and_validate_data
from src.features.feature_engineering import create_customer_features
from src.metrics.retention_metrics import calculate_all_retention_metrics



# --------------------------------------------------
# 2. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Retention Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# 3. CUSTOM DESIGN
# --------------------------------------------------

st.markdown(
    """
    <style>

    /* Main application background */

    .stApp {
        background: linear-gradient(135deg, #11121B, #151626);
        color: #F5F3FF;
    }

    /* Main content */

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Sidebar background */

    [data-testid="stSidebar"] {
        background090a14825;
        border-right: 1px solid #292A3B;
    }
    /* Hide Streamlit's automatic navigation */

[data-testid="stSidebarNav"] {
    display: none;
}
    /* Sidebar branding */

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 15px 5px 12px 5px;
    }

    .sidebar-logo {
        width: 48px;
        height: 48px;
        min-width: 48px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 14px;
        background: linear-gradient(135deg, #7C3AED, #2563EB);
        font-size: 25px;
        box-shadow: 0 5px 20px rgba(124, 58, 237, 0.25);
    }

    .brand-title {
        color: #F5F3FF;
        font-size: 15px;
        font-weight: 800;
        letter-spacing: 1.3px;
    }

    .brand-subtitle {
        color: #A78BFA;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 1.3px;
    }

    .sidebar-description {
        color: #9292A8;
        font-size: 10px;
        letter-spacing: 1.2px;
        padding: 3px 5px 18px 5px;
    }

    .sidebar-section {
        color: #A78BFA;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.5px;
        padding: 12px 5px;
    }
    
    /* Navigation links */

    [data-testid="stSidebar"] [data-testid="stPageLink"] {
        width: 100%;
        margin-bottom: 8px;
    }

    [data-testid="stSidebar"] [data-testid="stPageLink"] a {
        min-height: 48px;
        width: 100%;
        box-sizing: border-box;
        display: flex;
        align-items: center;
        padding: 12px 14px;
        border-radius: 10px;
        background: #202132;
        border: 1px solid #34354B;
        color: #D8D8E6;
        font-size: 13px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
        background: #2A2942;
        border-color: #8B5CF6;
        color: #FFFFFF;
    }

    /* Sidebar footer */

    .sidebar-footer {
        margin-top: 35px;
        padding: 15px 5px;
        border-top: 1px solid #34354B;
    }

    .footer-label {
        color: #9292A8;
        font-size: 10px;
        letter-spacing: 1.3px;
        font-weight: 700;
    }

    .footer-title {
        color: #C4B5FD;
        font-size: 13px;
        font-weight: 800;
        margin-top: 8px;
    }

    .footer-caption {
        color: #9292A8;
        font-size: 11px;
        margin-top: 5px;
    }

    /* Metric cards */

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #222338, #1B1C2B);
        border: 1px solid #34354B;
        padding: 20px;
        border-radius: 14px;
    }

    [data-testid="stMetricValue"] {
        color: #F5F3FF;
        font-weight: 700;
    }

    /* Tables */

    [data-testid="stDataFrame"] {
        border: 1px solid #34354B;
        border-radius: 12px;
    }

    /* Expanders */

    [data-testid="stExpander"] {
        border: 1px solid #34354B;
        border-radius: 12px;
    }

    /* Headings */

    h1, h2, h3 {
        color: #F5F3FF;
        letter-spacing: -0.5px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# 4. SHARED SIDEBAR

render_sidebar()


# --------------------------------------------------
# 5. LOAD CUSTOMER DATA
# --------------------------------------------------

@st.cache_data
def load_customer_data():

    data_path = (
        PROJECT_ROOT
        / "data"
        / "processed"
        / "European_Bank_cleaned.csv"
    )

    df = load_and_validate_data(data_path)

    df = create_customer_features(df)

    return df


try:

    df = load_customer_data()

    metrics = calculate_all_retention_metrics(df)

except Exception as error:

    st.error(f"Dashboard data loading failed: {error}")

    st.stop()


# --------------------------------------------------
# 6. MAIN DASHBOARD HEADER
# --------------------------------------------------

st.markdown(
    dedent("""
    <div style="text-align:center; padding:20px 10px 25px 10px;">
        <h1 style="font-size:36px; font-weight:800;">
    🏦 Customer Retention Analytics
        </h1>
        <p style="color:#A5A5BA; font-size:15px;">
            Understand customers. Discover patterns.
            Strengthen retention.
        </p>
        <span style="
            display:inline-block;
            background:#1D302A;
            border:1px solid #286448;
            border-radius:20px;
            padding:7px 16px;
            color:#6EE7B7;
            font-size:11px;
            font-weight:700;
        ">
            ● SYSTEM ONLINE
        </span>
    </div>
    """),
    unsafe_allow_html=True
)


# --------------------------------------------------
# 7. DATA LOADING STATUS
# --------------------------------------------------

st.success(
    "Customer dataset loaded and validated successfully."
)


# --------------------------------------------------
# 8. BUSINESS OVERVIEW
# --------------------------------------------------

st.header("Business Overview")

total_customers = len(df)

retained_customers = int((df["Exited"] == 0).sum())

churned_customers = int((df["Exited"] == 1).sum())

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

with col2:

    st.metric(
        "Retained Customers",
        f"{retained_customers:,}"
    )

with col3:

    st.metric(
        "Churned Customers",
        f"{churned_customers:,}"
    )


# --------------------------------------------------
# 9. KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.header("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Overall Churn Rate",
        f"{metrics['Overall Churn Rate (%)']:.2f}%"
    )

with col2:

    st.metric(
        "Engagement Retention Ratio",
        f"{metrics['Engagement Retention Ratio']:.2f}x"
    )

with col3:

    st.metric(
        "Product Depth Index",
        f"{metrics['Product Depth Index']:.2f}"
    )


col4, col5, col6 = st.columns(3)

with col4:

    st.metric(
        "High-Balance Disengagement Rate",
        f"{metrics['High-Balance Disengagement Rate (%)']:.2f}%"
    )

with col5:

    st.metric(
        "Credit Card Retention Difference",
        f"{metrics['Credit Card Retention Difference (pp)']:+.2f} pp"
    )

with col6:

    st.metric(
        "Relationship Strength Index",
        f"{metrics['Relationship Strength Index']:.2f}"
    )


# --------------------------------------------------
# 10. DATASET INFORMATION
# --------------------------------------------------

st.header("Dataset Information")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Dataset Dimensions")

    st.write(f"**Rows:** {df.shape[0]:,}")

    st.write(f"**Columns:** {df.shape[1]:,}")

    st.write(f"**Year:** {', '.join(map(str, sorted(df['Year'].unique())))}")


with col2:

    st.subheader("Customer Engagement")

    engagement_counts = (
        df["EngagementStatus"]
        .value_counts()
        .rename_axis("Engagement Status")
        .reset_index(name="Customer Count")
    )

    st.dataframe(
        engagement_counts,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# 11. IMPORTANT DATASET LIMITATIONS
# --------------------------------------------------

with st.expander("Important Dataset Limitations"):

    st.markdown(
        """
        - This dashboard analyzes historical customer churn records.
        - It does not predict future customer churn.
        - Individual product names and product usage information
          are not available in the dataset.
        - IsActiveMember is an activity indicator, not a complete
          measure of customer engagement.
        - The dataset contains records for 2025 only.
        - Observed relationships do not establish causation.
        - Relationship Strength Index is a rule-based analytical
          score, not a churn probability.
        """
    )


# --------------------------------------------------
# 12. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Customer Retention Analytics | Unified Mentor Project"
)
