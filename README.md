# Student Performance Analyzer

A Streamlit-based web application for analyzing student academic performance and identifying at-risk students.

## Features

- **Generate Sample Data**: Create realistic student performance data for testing
- **Upload CSV**: Import your own student data
- **Performance Analysis**: Calculate averages and identify at-risk students
- **Interactive Visualizations**: Score distributions, scatter plots, and more
- **Configurable Thresholds**: Adjust what defines an "at-risk" student
- **Export Data**: Download analysis results as CSV

## Installation

1. Navigate to the project directory:
   ```powershell
   cd C:\Users\reach\student-performance-analyzer
   ```

2. Create a virtual environment (recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   ```

3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

### Run the Web App

```powershell
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

### Command-Line Analysis

You can also run analysis from the command line:

```powershell
python analyzer.py
```

Or generate sample data:

```powershell
python data_generator.py
```

## CSV Format

If uploading your own data, ensure your CSV has these columns:

| Column | Description |
|--------|-------------|
| Student_ID | Unique identifier |
| Name | Student's full name |
| Math_Score | Math score (0-100) |
| Science_Score | Science score (0-100) |
| Attendance_Rate | Attendance percentage (0-100) |

## At-Risk Criteria

Students are flagged as "At-Risk" if they meet either condition:
- Average score below the threshold (default: 60)
- Attendance rate below the threshold (default: 75%)

Both thresholds are adjustable in the sidebar.
