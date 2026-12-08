
import sys
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data.preprocessing import load_and_validate_data
from src.features.feature_engineering import create_customer_features
from app.components.sidebar import render_sidebar

st.set_page_config(
    page_title="Retention Strength",
    page_icon="📈",
    layout="wide"
)


# ==========================================
# 2. LOAD CUSTOMER DATA
# ==========================================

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


df = load_customer_data()

required_columns = [
    "CustomerId",
    "IsActiveMember",
    "NumOfProducts",
    "Exited"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {', '.join(missing_columns)}"
    )
    st.stop()


# ==========================================
# 3. SHARED SIDEBAR
# ==========================================

render_sidebar()


# ==========================================
# 4. PAGE HEADER
# ==========================================

st.title("📈 Retention Strength")

st.markdown(
    '<div style="'
    'background:linear-gradient(135deg,#171825,#25213D);'
    'padding:20px 25px;'
    'border-radius:12px;'
    'border:1px solid #34354B;'
    'margin-bottom:25px;'
    '">'
    '<div style="color:#A5A5BA;font-size:14px;">'
    'Measure customer relationship strength, understand retention '
    'patterns, and identify the customer groups with stronger '
    'historical loyalty.'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 5. CALCULATE RETENTION STRENGTH
# ==========================================

# Relationship strength score:
# +1 for an active customer
# +1 for a customer holding exactly two products

df = df.copy()

df["RetentionStrengthScore"] = (
    (df["IsActiveMember"] == 1).astype(int)
    + (df["NumOfProducts"] == 2).astype(int)
)

# Segment labels

score_labels = {
    0: "Weak Relationship",
    1: "Moderate Relationship",
    2: "Strong Relationship"
}

df["RelationshipSegment"] = (
    df["RetentionStrengthScore"].map(score_labels)
)

# Overall metrics

total_customers = len(df)

retained_customers = int((df["Exited"] == 0).sum())

churned_customers = int((df["Exited"] == 1).sum())

overall_retention_rate = (
    retained_customers / total_customers * 100
    if total_customers > 0 else 0
)

average_strength_score = (
    df["RetentionStrengthScore"].mean()
    if total_customers > 0 else 0
)

# Strong relationship segment

strong_df = df[df["RetentionStrengthScore"] == 2]

strong_customers = len(strong_df)

strong_retention_rate = (
    (strong_df["Exited"] == 0).mean() * 100
    if strong_customers > 0 else 0
)


# ==========================================
# 6. RETENTION STRENGTH KPI CARDS
# ==========================================

st.markdown("## Retention Strength Snapshot")

st.caption(
    "Key indicators describing customer loyalty and relationship strength."
)

kpi_cards = [
    {
        "label": "TOTAL CUSTOMERS",
        "value": f"{total_customers:,}",
        "description": "Customers analyzed",
        "color": "#A78BFA"
    },
    {
        "label": "OVERALL RETENTION RATE",
        "value": f"{overall_retention_rate:.2f}%",
        "description": f"{retained_customers:,} retained customers",
        "color": "#34D399"
    },
    {
        "label": "STRONG RELATIONSHIPS",
        "value": f"{strong_customers:,}",
        "description": "Customers with strength score 2",
        "color": "#38BDF8"
    },
    {
        "label": "AVERAGE STRENGTH SCORE",
        "value": f"{average_strength_score:.2f}/2",
        "description": "Average relationship score",
        "color": "#F59E0B"
    }
]

kpi_columns = st.columns(4)

for column, item in zip(kpi_columns, kpi_cards):

    with column:

        st.markdown(
            f'<div style="'
            f'background:linear-gradient(145deg,#202133,#191A2A);'
            f'border:1px solid #34354B;'
            f'border-radius:12px;'
            f'padding:22px 18px;'
            f'min-height:145px;'
            f'">'
            f'<div style="'
            f'color:#A5A5BA;'
            f'font-size:11px;'
            f'font-weight:800;'
            f'letter-spacing:1px;'
            f'margin-bottom:15px;'
            f'">{item["label"]}</div>'
            f'<div style="'
            f'color:#F5F3FF;'
            f'font-size:29px;'
            f'font-weight:800;'
            f'margin-bottom:10px;'
            f'">{item["value"]}</div>'
            f'<div style="'
            f'background:{item["color"]};'
            f'width:42px;'
            f'height:3px;'
            f'border-radius:5px;'
            f'margin-bottom:10px;'
            f'"></div>'
            f'<div style="'
            f'color:#9292A8;'
            f'font-size:12px;'
            f'">{item["description"]}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

st.markdown("")
st.divider()


# ==========================================
# 7. RETENTION BY RELATIONSHIP STRENGTH
# ==========================================

st.markdown("## Retention by Relationship Strength")

st.caption(
    "Compare historical customer retention across weak, moderate, "
    "and strong relationship groups."
)

score_summary = (
    df.groupby(
        ["RetentionStrengthScore", "RelationshipSegment"],
        observed=True
    )
    .agg(
        TotalCustomers=("CustomerId", "count"),
        RetainedCustomers=("Exited", lambda x: (x == 0).sum()),
        ChurnedCustomers=("Exited", "sum")
    )
    .reset_index()
    .sort_values("RetentionStrengthScore")
)

score_summary["RetentionRate"] = (
    score_summary["RetainedCustomers"]
    / score_summary["TotalCustomers"]
    * 100
)

score_summary["ChurnRate"] = (
    score_summary["ChurnedCustomers"]
    / score_summary["TotalCustomers"]
    * 100
)

retention_chart = (
    alt.Chart(score_summary)
    .mark_bar(
        cornerRadiusEnd=5,
        color="#10B981"
    )
    .encode(
        x=alt.X(
            "RelationshipSegment:N",
            title="Relationship Strength",
            sort=[
                "Weak Relationship",
                "Moderate Relationship",
                "Strong Relationship"
            ]
        ),
        y=alt.Y(
            "RetentionRate:Q",
            title="Retention Rate (%)",
            scale=alt.Scale(domain=[0, 100])
        ),
        tooltip=[
            alt.Tooltip(
                "RelationshipSegment:N",
                title="Relationship"
            ),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Total Customers",
                format=","
            ),
            alt.Tooltip(
                "RetainedCustomers:Q",
                title="Retained Customers",
                format=","
            ),
            alt.Tooltip(
                "RetentionRate:Q",
                title="Retention Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=330,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
)

with st.container(border=True):
    st.altair_chart(
        retention_chart,
        use_container_width=True
    )


# ==========================================
# 8. CUSTOMER DISTRIBUTION BY STRENGTH
# ==========================================

st.markdown("## Customer Distribution by Relationship Strength")

distribution_chart = (
    alt.Chart(score_summary)
    .mark_arc(
        innerRadius=75,
        outerRadius=135,
        stroke="#191A2A",
        strokeWidth=3
    )
    .encode(
        theta=alt.Theta(
            "TotalCustomers:Q",
            stack=True
        ),
        color=alt.Color(
            "RelationshipSegment:N",
            scale=alt.Scale(
                domain=[
                    "Weak Relationship",
                    "Moderate Relationship",
                    "Strong Relationship"
                ],
                range=[
                    "#DB2777",
                    "#8B5CF6",
                    "#10B981"
                ]
            ),
            legend=alt.Legend(title="Relationship Group")
        ),
        tooltip=[
            "RelationshipSegment:N",
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Customers",
                format=","
            ),
            alt.Tooltip(
                "RetentionRate:Q",
                title="Retention Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=350,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_legend(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA"
    )
)

with st.container(border=True):
    st.altair_chart(
        distribution_chart,
        use_container_width=True
    )


# ==========================================
# 9. ENGAGEMENT AND PRODUCT COMBINATION
# ==========================================

st.markdown("## Engagement and Product Relationship")

st.caption(
    "Explore how customer activity and product count are associated "
    "with historical retention."
)

combination_summary = (
    df.groupby(
        ["IsActiveMember", "NumOfProducts"]
    )
    .agg(
        TotalCustomers=("CustomerId", "count"),
        RetainedCustomers=("Exited", lambda x: (x == 0).sum())
    )
    .reset_index()
)

combination_summary["RetentionRate"] = (
    combination_summary["RetainedCustomers"]
    / combination_summary["TotalCustomers"]
    * 100
)

combination_summary["EngagementStatus"] = (
    combination_summary["IsActiveMember"]
    .map({0: "Inactive", 1: "Active"})
)

combination_chart = (
    alt.Chart(combination_summary)
    .mark_rect(
        cornerRadius=5
    )
    .encode(
        x=alt.X(
            "NumOfProducts:O",
            title="Number of Products"
        ),
        y=alt.Y(
            "EngagementStatus:N",
            title="Engagement Status",
            sort=["Active", "Inactive"]
        ),
        color=alt.Color(
            "RetentionRate:Q",
            title="Retention Rate (%)",
            scale=alt.Scale(
                scheme="tealblues",
                domain=[0, 100]
            )
        ),
        tooltip=[
            "EngagementStatus:N",
            alt.Tooltip("NumOfProducts:O"),
            alt.Tooltip(
                "TotalCustomers:Q",
                title="Customers",
                format=","
            ),
            alt.Tooltip(
                "RetentionRate:Q",
                title="Retention Rate",
                format=".2f"
            )
        ]
    )
    .properties(
        height=180,
        background="transparent"
    )
    .configure_view(strokeOpacity=0)
    .configure_axis(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA",
        gridColor="#34354B"
    )
    .configure_legend(
        labelColor="#A5A5BA",
        titleColor="#A5A5BA"
    )
)

with st.container(border=True):
    st.altair_chart(
        combination_chart,
        use_container_width=True
    )


# ==========================================
# 10. RETENTION STRENGTH SUMMARY TABLE
# ==========================================

st.markdown("## Retention Strength Summary")

st.caption(
    "Detailed customer distribution and retention performance "
    "for each relationship group."
)

table_rows = ""

for _, row in score_summary.iterrows():

    table_rows += (
        "<tr>"
        f'<td>{int(row["RetentionStrengthScore"])}</td>'
        f'<td>{row["RelationshipSegment"]}</td>'
        f'<td>{int(row["TotalCustomers"]):,}</td>'
        f'<td>{int(row["RetainedCustomers"]):,}</td>'
        f'<td>{int(row["ChurnedCustomers"]):,}</td>'
        f'<td>{row["RetentionRate"]:.2f}%</td>'
        "</tr>"
    )

st.markdown(
    '<style>'
    '.retention-table-wrapper {'
    'width:100%;'
    'overflow-x:auto;'
    'border:1px solid #34354B;'
    'border-radius:10px;'
    'margin-top:12px;'
    '}'
    '.retention-table {'
    'width:100%;'
    'border-collapse:collapse;'
    'background:#191A2A;'
    'color:#F5F3FF;'
    'font-size:12px;'
    'line-height:1.2;'
    '}'
    '.retention-table th {'
    'background:#303148;'
    'color:#C4B5FD;'
    'font-weight:800;'
    'text-align:left;'
    'padding:9px 12px;'
    'border:1px solid #414259;'
    'white-space:nowrap;'
    '}'
    '.retention-table td {'
    'padding:8px 12px;'
    'border:1px solid #414259;'
    'color:#E5E7EB;'
    'white-space:nowrap;'
    '}'
    '.retention-table tbody tr:nth-child(odd) {'
    'background:#191A2A;'
    '}'
    '.retention-table tbody tr:nth-child(even) {'
    'background:#26283B;'
    '}'
    '.retention-table tbody tr:hover {'
    'background:#303148;'
    '}'
    '</style>'
    '<div class="retention-table-wrapper">'
    '<table class="retention-table">'
    '<thead><tr>'
    '<th>Strength Score</th>'
    '<th>Relationship Group</th>'
    '<th>Total Customers</th>'
    '<th>Retained Customers</th>'
    '<th>Churned Customers</th>'
    '<th>Retention Rate</th>'
    '</tr></thead>'
    f'<tbody>{table_rows}</tbody>'
    '</table>'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 11. AUTOMATIC RETENTION INSIGHTS
# ==========================================

st.markdown("## Key Retention Insights")

if not score_summary.empty:

    best_segment = score_summary.loc[
        score_summary["RetentionRate"].idxmax()
    ]

    weakest_segment = score_summary.loc[
        score_summary["RetentionRate"].idxmin()
    ]

    insights = [
        (
            "Strongest Relationship Group",
            f'{best_segment["RelationshipSegment"]} has the highest '
            f'historical retention rate at '
            f'{best_segment["RetentionRate"]:.2f}%.'
        ),
        (
            "Weakest Relationship Group",
            f'{weakest_segment["RelationshipSegment"]} has the lowest '
            f'historical retention rate at '
            f'{weakest_segment["RetentionRate"]:.2f}%.'
        ),
        (
            "Average Relationship Strength",
            f'The average relationship strength score is '
            f'{average_strength_score:.2f} out of 2.'
        ),
        (
            "Strong Relationship Customers",
            f'{strong_customers:,} customers have a strong relationship '
            f'score, with a historical retention rate of '
            f'{strong_retention_rate:.2f}%.'
        )
    ]

    for heading, description in insights:

        st.markdown(
            f'<div style="'
            f'background:#202133;'
            f'border:1px solid #34354B;'
            f'border-left:4px solid #A78BFA;'
            f'border-radius:10px;'
            f'padding:15px 19px;'
            f'margin-bottom:12px;'
            f'">'
            f'<div style="color:#C4B5FD;'
            f'font-size:14px;font-weight:800;'
            f'margin-bottom:6px;">'
            f'{heading}'
            f'</div>'
            f'<div style="color:#D1D1E0;font-size:13px;">'
            f'{description}'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True
        )


# ==========================================
# 12. RETENTION RECOMMENDATIONS
# ==========================================

st.markdown("## Recommended Retention Strategies")

recommendations = [
    (
        "Strengthen Customer Engagement",
        "Identify inactive customers and use relevant communication "
        "and personalized engagement campaigns."
    ),
    (
        "Improve Customer Relationships",
        "Understand customer needs and encourage meaningful product "
        "relationships instead of focusing only on product quantity."
    ),
    (
        "Monitor Weak Relationship Groups",
        "Prioritize customers with lower relationship strength "
        "for further investigation and retention support."
    ),
    (
        "Measure Retention Continuously",
        "Track customer activity and retention trends over time "
        "to evaluate whether retention initiatives are working."
    )
]

for heading, description in recommendations:

    st.markdown(
        f'<div style="'
        f'background:#172B2A;'
        f'border:1px solid #28504A;'
        f'border-left:4px solid #10B981;'
        f'border-radius:10px;'
        f'padding:15px 19px;'
        f'margin-bottom:12px;'
        f'">'
        f'<div style="color:#6EE7B7;'
        f'font-size:14px;font-weight:800;'
        f'margin-bottom:6px;">'
        f'{heading}'
        f'</div>'
        f'<div style="color:#D1D1E0;font-size:13px;">'
        f'{description}'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 13. ANALYSIS LIMITATIONS
# ==========================================

st.markdown("## Analysis Limitations")

with st.expander("Important considerations"):

    st.markdown(
        """
        - **Rule-based score:** Relationship strength is calculated
          using two indicators: active membership and holding exactly
          two products.
        - **Not a predictive model:** The score does not estimate
          the probability of future customer retention.
        - **Historical analysis:** Retention rates describe the
          customers in the available dataset.
        - **No causation:** A higher score associated with higher
          retention does not prove that the score caused retention.
        - **Product usage limitation:** The dataset records product
          count, not actual product usage or customer satisfaction.
        - **Limited engagement measure:** IsActiveMember is only
          a proxy for customer engagement.
        """
    )


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "Retention Strength | European Bank Customer Dataset | "
    "Unified Mentor Project"
)

