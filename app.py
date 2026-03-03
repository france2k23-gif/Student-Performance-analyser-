import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_generator import generate_sample_data, get_sample_csv_path
from analyzer import StudentAnalyzer

st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Student Performance Analyzer")
st.markdown("---")

# Sidebar for data input
with st.sidebar:
    st.header("📁 Data Source")
    
    data_option = st.radio(
        "Choose data source:",
        ["Generate Sample Data", "Upload CSV"]
    )
    
    if data_option == "Generate Sample Data":
        num_students = st.slider("Number of students", 10, 100, 30)
        if st.button("Generate Data", type="primary"):
            df = generate_sample_data(num_students)
            st.session_state['df'] = df
            st.success(f"Generated {num_students} student records!")
    else:
        uploaded_file = st.file_uploader("Upload CSV", type=['csv'])
        if uploaded_file:
            df = pd.read_csv(uploaded_file)
            st.session_state['df'] = df
            st.success("File uploaded successfully!")
    
    st.markdown("---")
    st.header("⚙️ At-Risk Thresholds")
    score_threshold = st.slider("Min Average Score", 0, 100, 60)
    attendance_threshold = st.slider("Min Attendance %", 0, 100, 75)

# Main content
if 'df' in st.session_state:
    df = st.session_state['df']
    analyzer = StudentAnalyzer(df, score_threshold, attendance_threshold)
    
    # Summary metrics
    st.header("📈 Class Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Students", len(df))
    with col2:
        st.metric("Math Average", f"{analyzer.math_average:.1f}")
    with col3:
        st.metric("Science Average", f"{analyzer.science_average:.1f}")
    with col4:
        at_risk_count = len(analyzer.get_at_risk_students())
        st.metric("At-Risk Students", at_risk_count, delta=None)
    
    st.markdown("---")
    
    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["📋 All Students", "⚠️ At-Risk Students", "📊 Visualizations", "📥 Export"])
    
    with tab1:
        st.subheader("All Student Records")
        display_df = analyzer.get_analysis_df()
        st.dataframe(display_df, use_container_width=True, hide_index=True)
    
    with tab2:
        st.subheader("At-Risk Students")
        st.markdown(f"*Students with average score below {score_threshold} or attendance below {attendance_threshold}%*")
        
        at_risk_df = analyzer.get_at_risk_students()
        if len(at_risk_df) > 0:
            st.dataframe(at_risk_df, use_container_width=True, hide_index=True)
            
            # Breakdown
            col1, col2 = st.columns(2)
            with col1:
                low_score = len(at_risk_df[at_risk_df['Average_Score'] < score_threshold])
                st.info(f"📉 Low Score: {low_score} students")
            with col2:
                low_attendance = len(at_risk_df[at_risk_df['Attendance_Rate'] < attendance_threshold])
                st.warning(f"🚫 Low Attendance: {low_attendance} students")
        else:
            st.success("No at-risk students found!")
    
    with tab3:
        st.subheader("Performance Visualizations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Score distribution
            fig_scores = go.Figure()
            fig_scores.add_trace(go.Histogram(x=df['Math_Score'], name='Math', opacity=0.7))
            fig_scores.add_trace(go.Histogram(x=df['Science_Score'], name='Science', opacity=0.7))
            fig_scores.update_layout(
                title="Score Distribution",
                xaxis_title="Score",
                yaxis_title="Count",
                barmode='overlay'
            )
            st.plotly_chart(fig_scores, use_container_width=True)
        
        with col2:
            # Math vs Science scatter
            analysis_df = analyzer.get_analysis_df()
            fig_scatter = px.scatter(
                analysis_df,
                x='Math_Score',
                y='Science_Score',
                color='Status',
                hover_data=['Name', 'Average_Score'],
                title="Math vs Science Scores",
                color_discrete_map={'At-Risk': 'red', 'Good Standing': 'green'}
            )
            st.plotly_chart(fig_scatter, use_container_width=True)
        
        # Attendance vs Performance
        fig_attendance = px.scatter(
            analysis_df,
            x='Attendance_Rate',
            y='Average_Score',
            color='Status',
            hover_data=['Name'],
            title="Attendance vs Average Score",
            color_discrete_map={'At-Risk': 'red', 'Good Standing': 'green'}
        )
        fig_attendance.add_hline(y=score_threshold, line_dash="dash", line_color="orange", 
                                  annotation_text=f"Score Threshold ({score_threshold})")
        fig_attendance.add_vline(x=attendance_threshold, line_dash="dash", line_color="orange",
                                  annotation_text=f"Attendance Threshold ({attendance_threshold}%)")
        st.plotly_chart(fig_attendance, use_container_width=True)
    
    with tab4:
        st.subheader("Export Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            csv_all = analyzer.get_analysis_df().to_csv(index=False)
            st.download_button(
                label="📥 Download All Students (CSV)",
                data=csv_all,
                file_name="all_students_analysis.csv",
                mime="text/csv"
            )
        
        with col2:
            csv_at_risk = analyzer.get_at_risk_students().to_csv(index=False)
            st.download_button(
                label="⚠️ Download At-Risk Students (CSV)",
                data=csv_at_risk,
                file_name="at_risk_students.csv",
                mime="text/csv"
            )

else:
    st.info("👈 Use the sidebar to generate sample data or upload a CSV file to get started.")
    
    st.markdown("### Expected CSV Format")
    st.markdown("""
    Your CSV should contain the following columns:
    - `Student_ID`: Unique identifier for each student
    - `Name`: Student's name
    - `Math_Score`: Score in Math (0-100)
    - `Science_Score`: Score in Science (0-100)
    - `Attendance_Rate`: Attendance percentage (0-100)
    """)
    
    # Show sample format
    sample_df = pd.DataFrame({
        'Student_ID': ['S001', 'S002', 'S003'],
        'Name': ['Alice', 'Bob', 'Charlie'],
        'Math_Score': [85, 72, 55],
        'Science_Score': [90, 68, 48],
        'Attendance_Rate': [95, 82, 65]
    })
    st.dataframe(sample_df, hide_index=True)
