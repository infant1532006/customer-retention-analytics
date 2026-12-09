
import streamlit as st
from textwrap import dedent


def render_sidebar():

    # --------------------------------
    # SIDEBAR CSS
    # --------------------------------

    st.markdown(
        dedent("""
        <style>

        [data-testid="stSidebar"] {
            background: #171825;
            border-right: 1px solid #292A3B;
        }
        /* Remove gap between sidebar and main dashboard */
[data-testid="stAppViewContainer"] {
    gap: 0 !important;
}

[data-testid="stMain"] {
    margin-left: 0 !important;
    padding-left: 0 !important;
}

/* Keep dashboard content padding controlled */
[data-testid="stMainBlockContainer"] {
    padding-left: 2rem !important;
}
        [data-testid="stSidebarNav"] {
            display: none;
        }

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
        /* Navigation cards - same design as Main Dashboard */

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
        </style>
        """),
        unsafe_allow_html=True
    )

    # --------------------------------
    # SIDEBAR BRANDING
    # --------------------------------

    with st.sidebar:

        st.markdown(
            dedent("""
            <div class="sidebar-brand">
                <div class="sidebar-logo">🏦</div>
                <div>
                    <div class="brand-title">RETENTION</div>
                    <div class="brand-subtitle">INTELLIGENCE</div>
                </div>
            </div>

            <div class="sidebar-description">
                BANKING ANALYTICS PLATFORM
            </div>
            """),
            unsafe_allow_html=True
        )

        st.divider()

        # --------------------------------
        # NAVIGATION
        # --------------------------------

        st.markdown(
            '<div class="sidebar-section">MAIN NAVIGATION</div>',
            unsafe_allow_html=True
        )

        st.page_link(
            "streamlit_app.py",
            label="Main Dashboard",
            icon="🏠"
        )

        st.page_link(
            "pages/01_Engagement_Overview.py",
            label="Engagement Overview",
            icon="📊"
        )

        st.page_link(
            "pages/02_Product_Utilization.py",
            label="Product Utilization",
            icon="📦"
        )

        st.page_link(
            "pages/03_Customer_Risk_Analysis.py",
            label="Customer Risk Analysis",
            icon="⚠️"
        )

        st.page_link(
            "pages/04_Retention_Strength.py",
            label="Retention Strength",
            icon="📈"
        )

        # --------------------------------
        # SIDEBAR FOOTER
        # --------------------------------

        st.markdown(
            """
            <div style="border-top:1px solid #34354B; margin-top:30px; padding:20px 5px;">
                <div style="color:#9292A8; font-size:10px; letter-spacing:1.3px; font-weight:700;">
                    PROJECT DEVELOPED UNDER
                </div>
                <div style="color:#C4B5FD; font-size:14px; font-weight:800; margin-top:10px;">
                    UNIFIED MENTOR
                </div>
                <div style="color:#9292A8; font-size:11px; margin-top:6px;">
                    Customer Analytics & Retention Strategy
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
