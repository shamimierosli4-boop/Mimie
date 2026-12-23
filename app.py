
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

# Custom dashboard design
st.markdown("""
<style>
.main {
    background-color: #F7F9FC;
}
h1 {
    color: #17365D;
    font-weight: 800;
}
h2, h3 {
    color: #24476B;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E5EAF1;
}
</style>
""", unsafe_allow_html=True)

# Load dataset
df = pd.read_csv("StudentsPerformance_Cleaned.csv")

# Dashboard title
st.title("🎓 Student Academic Performance Dashboard")
st.markdown("""
Explore student examination results and examine how different
student characteristics are associated with academic performance.
""")

st.divider()

# Sidebar filters
st.sidebar.title("🔎 Dashboard Filters")

gender = st.sidebar.multiselect(
    "Select Gender",
    sorted(df["gender"].unique()),
    default=sorted(df["gender"].unique())
)

lunch = st.sidebar.multiselect(
    "Select Lunch Type",
    sorted(df["lunch"].unique()),
    default=sorted(df["lunch"].unique())
)

prep = st.sidebar.multiselect(
    "Test Preparation",
    sorted(df["test_preparation_course"].unique()),
    default=sorted(df["test_preparation_course"].unique())
)

filtered_df = df[
    (df["gender"].isin(gender)) &
    (df["lunch"].isin(lunch)) &
    (df["test_preparation_course"].isin(prep))
]

if filtered_df.empty:
    st.warning("No students match the selected filters.")
    st.stop()

# KPI metrics
st.subheader("📊 Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered_df))
col2.metric("Math Average", f"{filtered_df['math_score'].mean():.2f}")
col3.metric("Reading Average", f"{filtered_df['reading_score'].mean():.2f}")
col4.metric("Writing Average", f"{filtered_df['writing_score'].mean():.2f}")

st.divider()

# Chart 1: Horizontal bar chart
st.subheader("1. Average Performance by Subject")

subject_data = pd.DataFrame({
    "Subject": ["Math", "Reading", "Writing"],
    "Average Score": [
        filtered_df["math_score"].mean(),
        filtered_df["reading_score"].mean(),
        filtered_df["writing_score"].mean()
    ]
})

fig1 = px.bar(
    subject_data,
    x="Average Score",
    y="Subject",
    orientation="h",
    color="Subject",
    text_auto=".2f",
    title="Average Scores Across Three Subjects",
    template="plotly_white"
)
fig1.update_layout(height=350, showlegend=False)
st.plotly_chart(fig1, width="stretch")

# Chart 2: Grouped bar chart
st.subheader("2. Academic Performance by Gender")

gender_data = filtered_df.groupby("gender")[
    ["math_score", "reading_score", "writing_score"]
].mean().reset_index()

gender_data = gender_data.melt(
    id_vars="gender",
    var_name="Subject",
    value_name="Average Score"
)

fig2 = px.bar(
    gender_data,
    x="gender",
    y="Average Score",
    color="Subject",
    barmode="group",
    text_auto=".2f",
    title="Subject Comparison by Gender",
    template="plotly_white"
)
fig2.update_layout(height=400)
st.plotly_chart(fig2, width="stretch")

# Chart 3: Donut chart
st.subheader("3. Student Distribution by Lunch Type")

lunch_data = filtered_df["lunch"].value_counts().reset_index()
lunch_data.columns = ["Lunch Type", "Number of Students"]

fig3 = px.pie(
    lunch_data,
    names="Lunch Type",
    values="Number of Students",
    hole=0.55,
    title="Student Distribution by Lunch Type",
    template="plotly_white"
)
fig3.update_traces(textposition="inside", textinfo="percent+label")
fig3.update_layout(height=400)
st.plotly_chart(fig3, width="stretch")

# Chart 4: Box plot
st.subheader("4. Score Distribution by Test Preparation")

box_data = filtered_df.melt(
    id_vars=["test_preparation_course"],
    value_vars=["math_score", "reading_score", "writing_score"],
    var_name="Subject",
    value_name="Score"
)

fig4 = px.box(
    box_data,
    x="Subject",
    y="Score",
    color="test_preparation_course",
    title="Score Distribution by Test Preparation",
    template="plotly_white"
)
fig4.update_layout(height=450)
st.plotly_chart(fig4, width="stretch")

# Chart 5: Scatter plot
st.subheader("5. Relationship Between Math and Reading Scores")

fig5 = px.scatter(
    filtered_df,
    x="math_score",
    y="reading_score",
    color="gender",
    size="average_score",
    hover_data=[
        "writing_score",
        "test_preparation_course",
        "lunch"
    ],
    title="Math Score vs Reading Score",
    template="plotly_white",
    opacity=0.7
)
fig5.update_layout(height=450)
st.plotly_chart(fig5, width="stretch")

# Chart 6: Histogram
st.subheader("6. Distribution of Overall Average Scores")

fig6 = px.histogram(
    filtered_df,
    x="average_score",
    color="gender",
    nbins=20,
    marginal="box",
    barmode="overlay",
    opacity=0.7,
    title="Distribution of Students' Average Scores",
    template="plotly_white"
)
fig6.update_layout(height=450)
st.plotly_chart(fig6, width="stretch")

# Chart 7: Parental education
st.subheader("7. Performance by Parental Education")

parent_data = filtered_df.groupby(
    "parental_level_of_education"
)[
    ["math_score", "reading_score", "writing_score"]
].mean().reset_index()

parent_data = parent_data.melt(
    id_vars="parental_level_of_education",
    var_name="Subject",
    value_name="Average Score"
)

fig7 = px.bar(
    parent_data,
    x="parental_level_of_education",
    y="Average Score",
    color="Subject",
    barmode="group",
    title="Average Scores by Parental Education",
    template="plotly_white"
)
fig7.update_layout(height=500, xaxis_tickangle=-25)
st.plotly_chart(fig7, width="stretch")

# Chart 8: Correlation heatmap
st.subheader("8. Correlation Between Examination Scores")

correlation = filtered_df[
    ["math_score", "reading_score", "writing_score"]
].corr()

fig8 = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation Heatmap",
    template="plotly_white"
)
fig8.update_layout(height=400)
st.plotly_chart(fig8, width="stretch")

# Dataset table
st.divider()
st.subheader("📋 Student Dataset")

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

st.success("Dashboard loaded successfully!")
