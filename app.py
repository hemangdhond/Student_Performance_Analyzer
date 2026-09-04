import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression

# Page settings
st.set_page_config(page_title="Student Analyzer Pro", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    h1 {
        text-align: center;
        color: #2E7D32;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>🎓 Student Performance Analyzer</h1>", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("📂 Upload Multiple Files")
files = st.sidebar.file_uploader("Upload CSV files", type=["csv"], accept_multiple_files=True)

all_data = []

# Main logic
if files:
    for file in files:
        df = pd.read_csv(file)

        # Clean column names
        df.columns = df.columns.str.strip()

        # Required columns
        required_cols = ['Name','Maths','Science','English','Attendance','StudyHours']

        if not all(col in df.columns for col in required_cols):
            st.error(f"{file.name} has incorrect format!")
        else:
            df['Total'] = df[['Maths','Science','English']].sum(axis=1)
            df['Source'] = file.name
            all_data.append(df)

    # Combine data
    data = pd.concat(all_data, ignore_index=True)

    # ===== MACHINE LEARNING (Linear Regression) =====
    X = data[['StudyHours', 'Attendance']]
    y = data['Total']

    model = LinearRegression()
    model.fit(X, y)

    # ===== Grade System =====
    def grade(m):
        if m >= 240:
            return "A"
        elif m >= 180:
            return "B"
        else:
            return "C"

    data['Grade'] = data['Total'].apply(grade)

    # ===== Overview =====
    st.subheader("📊 Overview")
    col1, col2, col3 = st.columns(3)

    col1.metric("👨‍🎓 Total Students", len(data))
    col2.metric("🏆 Highest Score", data['Total'].max())
    col3.metric("📉 Average Score", round(data['Total'].mean(), 2))

    # ===== Data Table =====
    st.subheader("📋 Combined Data")
    st.dataframe(data)

    # ===== Charts =====
    st.subheader("📈 Performance Charts")

    col1, col2 = st.columns(2)

    fig1 = px.bar(
        data, x='Name', y='Total', color='Grade',
        title="Total Marks",
        color_discrete_map={'A':'blue','B':'orange','C':'red'}
    )
    col1.plotly_chart(fig1, use_container_width=True)

    fig2 = px.pie(
        data, names='Grade',
        title="Grade Distribution",
        color_discrete_map={'A':'blue','B':'orange','C':'red'}
    )
    col2.plotly_chart(fig2, use_container_width=True)

    # ===== Scatter Plot =====
    st.subheader("📊 Study vs Performance")
    fig3 = px.scatter(
        data, x='StudyHours', y='Total', color='Grade',
        size='Attendance', hover_data=['Name'],
        color_discrete_map={'A':'blue','B':'orange','C':'red'}
    )
    st.plotly_chart(fig3, use_container_width=True)

    # ===== Weak Students =====
    st.subheader("⚠️ At Risk Students")
    weak = data[(data['Total'] < 180) & (data['Attendance'] < 75)]

    if len(weak) > 0:
        st.error("Some students need attention!")
        st.dataframe(weak)
    else:
        st.success("All students are performing well!")

    # ===== Insights =====
    st.subheader("🧠 Smart Insights")
    avg_high = data[data['StudyHours'] > 3]['Total'].mean()
    avg_low = data[data['StudyHours'] <= 3]['Total'].mean()

    if avg_high > avg_low:
        st.info("📌 Students who study more tend to score higher!")

    # ===== Prediction Feature =====
    st.subheader("🤖 Predict Student Marks")

    study_hours = st.number_input("Study Hours", 0.0, 12.0)
    attendance = st.number_input("Attendance (%)", 0, 100)

    if st.button("Predict"):
        result = model.predict([[study_hours, attendance]])
        st.success(f"📈 Predicted Marks: {result[0]:.2f}")

    # ===== Download =====
    st.subheader("📥 Download Report")

    csv = data.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="⬇️ Download Full Report (CSV)",
        data=csv,
        file_name='student_report.csv',
        mime='text/csv',
    )

else:
    st.warning("📁 Please upload one or more CSV files to continue")