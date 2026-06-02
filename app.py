import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="AI Fitness Analytics Dashboard",
    page_icon="🏋️",
    layout="wide",
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
.main {
    background-color: #0f172a;
}

.stApp {
    background: #0f172a;
    color: white;
}

.metric-card {
    background: linear-gradient(135deg,#1e293b,#334155);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}

h1,h2,h3,h4,h5 {
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.stButton>button {
    width:100%;
    border-radius:10px;
    height:50px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("gym_members_exercise_tracking.csv")

df = load_data()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("🏋️ Fitness Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analytics",
        "Workout Insights",
        "Data Explorer"
    ]
)

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------
if page == "Dashboard":

    st.title("🏋️ AI Fitness Analytics Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Members", len(df))

    with col2:
        st.metric(
            "Avg Calories",
            round(df["Calories_Burned"].mean())
        )

    with col3:
        st.metric(
            "Avg BMI",
            round(df["BMI"].mean(), 1)
        )

    with col4:
        st.metric(
            "Avg Age",
            round(df["Age"].mean())
        )

    st.divider()

    c1, c2 = st.columns(2)

    with c1:
        fig = px.histogram(
            df,
            x="Calories_Burned",
            nbins=30,
            title="Calories Burned Distribution"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with c2:
        fig = px.scatter(
            df,
            x="BMI",
            y="Calories_Burned",
            color="Workout_Type",
            title="BMI vs Calories Burned"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )

# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------
elif page == "Analytics":

    st.title("📊 Analytics")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.pie(
            df,
            names="Workout_Type",
            title="Workout Type Distribution"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:
        fig = px.box(
            df,
            x="Workout_Type",
            y="Calories_Burned",
            color="Workout_Type",
            title="Workout Type vs Calories"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Statistical Summary")
    st.dataframe(df.describe())

# --------------------------------------------------
# WORKOUT INSIGHTS
# --------------------------------------------------
elif page == "Workout Insights":

    st.title("🔥 Workout Insights")

    fig = px.bar(
        df.groupby("Workout_Type")["Calories_Burned"]
        .mean()
        .reset_index(),
        x="Workout_Type",
        y="Calories_Burned",
        title="Average Calories by Workout Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    fig = px.scatter(
        df,
        x="Session_Duration (hours)",
        y="Calories_Burned",
        color="Workout_Type",
        title="Workout Duration vs Calories"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# --------------------------------------------------
# DATA EXPLORER
# --------------------------------------------------
elif page == "Data Explorer":

    st.title("📁 Dataset Explorer")

    st.write("Shape:", df.shape)

    selected_cols = st.multiselect(
        "Select Columns",
        df.columns,
        default=list(df.columns[:5])
    )

    st.dataframe(df[selected_cols])

    csv = df.to_csv(index=False)

    st.download_button(
        "Download Dataset",
        csv,
        file_name="gym_data.csv",
        mime="text/csv"
    )