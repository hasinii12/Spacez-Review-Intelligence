import streamlit as st
import pandas as pd
import plotly.express as px

from review_analyzer import (
    normalize_rating,
    get_sentiment,
    detect_theme
)

from insights import (
    get_recommendation,
    get_priority
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Spacez Review Intelligence",
    page_icon="🏡",
    layout="wide"
)

st.title("🏡 Spacez Review Intelligence")
st.caption(
    "AI-powered review intelligence for Operations, Business, and Caretakers"
)

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Review Dataset",
    type=["xlsx"]
)

if uploaded_file:

    df = pd.read_excel(uploaded_file)

    # --------------------------------------------------
    # DATA PROCESSING
    # --------------------------------------------------

    df["normalized_rating"] = df.apply(
        normalize_rating,
        axis=1
    )

    df["Sentiment"] = df["review_text"].apply(
        get_sentiment
    )

    df["Theme"] = df["review_text"].apply(
        detect_theme
    )

    # --------------------------------------------------
    # KPI DASHBOARD
    # --------------------------------------------------

    st.header("📊 Executive Dashboard")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Reviews",
        len(df)
    )

    col2.metric(
        "Avg Rating",
        round(df["normalized_rating"].mean(), 2)
    )

    col3.metric(
        "Positive",
        len(df[df["Sentiment"] == "Positive"])
    )

    col4.metric(
        "Neutral",
        len(df[df["Sentiment"] == "Neutral"])
    )

    col5.metric(
        "Negative",
        len(df[df["Sentiment"] == "Negative"])
    )

    st.divider()

    # --------------------------------------------------
    # SENTIMENT CHART
    # --------------------------------------------------

    st.subheader("😊 Sentiment Distribution")

    sentiment_counts = (
        df["Sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_counts.columns = [
        "Sentiment",
        "Count"
    ]

    fig_sentiment = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count"
    )

    st.plotly_chart(
        fig_sentiment,
        use_container_width=True
    )

    # --------------------------------------------------
    # TABS
    # --------------------------------------------------

    operations_tab, business_tab, caretaker_tab = st.tabs(
        [
            "⚙️ Operations",
            "📈 Business",
            "👨‍💼 Caretakers"
        ]
    )

    # ==================================================
    # OPERATIONS TAB
    # ==================================================

    with operations_tab:

        st.subheader("Recurring Issues")

        issue_count = (
            df["Theme"]
            .str.split(", ")
            .explode()
            .value_counts()
            .reset_index()
        )

        issue_count.columns = [
            "Issue",
            "Frequency"
        ]

        issue_count["Priority"] = (
            issue_count["Frequency"]
            .apply(get_priority)
        )

        st.dataframe(
            issue_count,
            use_container_width=True
        )

        fig_issues = px.bar(
            issue_count,
            x="Issue",
            y="Frequency",
            title="Issue Frequency"
        )

        st.plotly_chart(
            fig_issues,
            use_container_width=True
        )

        st.subheader("🤖 AI Recommendations")

        for _, row in issue_count.iterrows():

            st.info(
                f"{row['Issue']} ({row['Priority']})\n\n"
                f"{get_recommendation(row['Issue'])}"
            )

    # ==================================================
    # BUSINESS TAB
    # ==================================================

    with business_tab:

        st.subheader("Property Performance")

        property_scores = (
            df.groupby("property_name")[
                "normalized_rating"
            ]
            .mean()
            .reset_index()
        )

        property_scores = property_scores.sort_values(
            by="normalized_rating",
            ascending=False
        )

        st.dataframe(
            property_scores,
            use_container_width=True
        )

        fig_property = px.bar(
            property_scores,
            x="property_name",
            y="normalized_rating",
            title="Average Property Ratings"
        )

        st.plotly_chart(
            fig_property,
            use_container_width=True
        )

        best_property = property_scores.iloc[0]
        worst_property = property_scores.iloc[-1]

        st.success(
            f"🏆 Best Property: {best_property['property_name']} "
            f"({best_property['normalized_rating']:.2f})"
        )

        st.error(
            f"⚠️ Worst Property: {worst_property['property_name']} "
            f"({worst_property['normalized_rating']:.2f})"
        )

    # ==================================================
    # CARETAKER TAB
    # ==================================================

    with caretaker_tab:

        st.subheader("Caretaker Analysis")

        controllable_issues = [
            "Communication",
            "Check-in Delay"
        ]

        caretaker_df = df[
            df["Theme"].str.contains(
                "|".join(controllable_issues),
                case=False,
                na=False
            )
        ]

        caretaker_summary = (
            caretaker_df.groupby(
                "caretaker_name"
            )
            .size()
            .reset_index(name="Issue Count")
        )

        st.dataframe(
            caretaker_summary,
            use_container_width=True
        )

        st.warning("""
### Caretaker Fairness Principle

Caretakers should only be evaluated on:

✅ Communication

✅ Check-in Experience

✅ Responsiveness

Not on:

❌ WiFi Issues

❌ Road Conditions

❌ Property Photos

❌ Building Policies

❌ Infrastructure Problems
""")

    # --------------------------------------------------
    # REVIEW DATA
    # --------------------------------------------------

    st.divider()

    st.subheader("📋 Review Data")

    st.dataframe(
        df,
        use_container_width=True
    )

    # --------------------------------------------------
    # EXECUTIVE SUMMARY
    # --------------------------------------------------

    st.divider()

    st.subheader("🧠 Executive Summary")

    st.info("""
Key Findings

• Reviews reveal recurring operational issues around cleanliness, heating, and check-in processes.

• Property-level issues should be separated from caretaker-level issues.

• Caretakers should only be evaluated using controllable hospitality factors.

• Recurring issues are more valuable than one-off complaints for decision making.

Recommended Focus Areas

1. Pool Maintenance

2. Housekeeping Quality

3. Heating Systems

4. Check-in Coordination

5. Guest Communication
""")