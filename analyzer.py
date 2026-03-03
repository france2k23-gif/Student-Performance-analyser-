import pandas as pd
import numpy as np


class StudentAnalyzer:
    """Analyzes student performance data and identifies at-risk students."""
    
    def __init__(
        self,
        df: pd.DataFrame,
        score_threshold: float = 60,
        attendance_threshold: float = 75
    ):
        """
        Initialize the analyzer with student data.
        
        Args:
            df: DataFrame with student data
            score_threshold: Minimum average score to not be at-risk
            attendance_threshold: Minimum attendance rate to not be at-risk
        """
        self.df = df.copy()
        self.score_threshold = score_threshold
        self.attendance_threshold = attendance_threshold
        self._calculate_metrics()
    
    def _calculate_metrics(self):
        """Calculate derived metrics for the data."""
        # Calculate average score for each student
        self.df['Average_Score'] = (
            self.df['Math_Score'] + self.df['Science_Score']
        ) / 2
        
        # Determine at-risk status
        self.df['Status'] = self.df.apply(
            lambda row: 'At-Risk' if (
                row['Average_Score'] < self.score_threshold or
                row['Attendance_Rate'] < self.attendance_threshold
            ) else 'Good Standing',
            axis=1
        )
        
        # Calculate class averages
        self.math_average = self.df['Math_Score'].mean()
        self.science_average = self.df['Science_Score'].mean()
        self.overall_average = self.df['Average_Score'].mean()
        self.attendance_average = self.df['Attendance_Rate'].mean()
    
    def get_analysis_df(self) -> pd.DataFrame:
        """
        Get the full analysis DataFrame.
        
        Returns:
            DataFrame with all students and calculated metrics
        """
        return self.df[[
            'Student_ID', 'Name', 'Math_Score', 'Science_Score',
            'Average_Score', 'Attendance_Rate', 'Status'
        ]].round(1)
    
    def get_at_risk_students(self) -> pd.DataFrame:
        """
        Get DataFrame of at-risk students.
        
        Returns:
            DataFrame containing only at-risk students
        """
        return self.df[self.df['Status'] == 'At-Risk'][[
            'Student_ID', 'Name', 'Math_Score', 'Science_Score',
            'Average_Score', 'Attendance_Rate'
        ]].round(1)
    
    def get_summary(self) -> dict:
        """
        Get a summary of class performance.
        
        Returns:
            Dictionary with summary statistics
        """
        at_risk = self.get_at_risk_students()
        
        return {
            'total_students': len(self.df),
            'math_average': round(self.math_average, 1),
            'science_average': round(self.science_average, 1),
            'overall_average': round(self.overall_average, 1),
            'attendance_average': round(self.attendance_average, 1),
            'at_risk_count': len(at_risk),
            'at_risk_percentage': round(len(at_risk) / len(self.df) * 100, 1),
            'top_performer': self.df.loc[self.df['Average_Score'].idxmax(), 'Name'],
            'top_score': round(self.df['Average_Score'].max(), 1)
        }
    
    def get_cli_report(self) -> str:
        """
        Generate a CLI-friendly text report.
        
        Returns:
            Formatted string report
        """
        summary = self.get_summary()
        at_risk_df = self.get_at_risk_students()
        
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║           STUDENT PERFORMANCE ANALYSIS REPORT                ║
╠══════════════════════════════════════════════════════════════╣
║  Total Students: {summary['total_students']:<44}║
║  Math Class Average: {summary['math_average']:<40}║
║  Science Class Average: {summary['science_average']:<37}║
║  Overall Average: {summary['overall_average']:<43}║
║  Average Attendance: {summary['attendance_average']}%{' ' * 39}║
╠══════════════════════════════════════════════════════════════╣
║  TOP PERFORMER: {summary['top_performer']} ({summary['top_score']}){' ' * (43 - len(summary['top_performer']) - len(str(summary['top_score'])))}║
╠══════════════════════════════════════════════════════════════╣
║  AT-RISK STUDENTS: {summary['at_risk_count']} ({summary['at_risk_percentage']}%){' ' * (40 - len(str(summary['at_risk_count'])) - len(str(summary['at_risk_percentage'])))}║
║  (Score < {self.score_threshold} or Attendance < {self.attendance_threshold}%){' ' * (36 - len(str(self.score_threshold)) - len(str(self.attendance_threshold)))}║
╚══════════════════════════════════════════════════════════════╝
"""
        
        if len(at_risk_df) > 0:
            report += "\nAt-Risk Students:\n"
            report += "-" * 60 + "\n"
            for _, row in at_risk_df.iterrows():
                report += f"  • {row['Name']}: Avg={row['Average_Score']}, Attendance={row['Attendance_Rate']}%\n"
        
        return report


def analyze_from_csv(filepath: str, score_threshold: float = 60, attendance_threshold: float = 75) -> StudentAnalyzer:
    """
    Create an analyzer from a CSV file.
    
    Args:
        filepath: Path to CSV file
        score_threshold: Minimum average score threshold
        attendance_threshold: Minimum attendance threshold
    
    Returns:
        StudentAnalyzer instance
    """
    df = pd.read_csv(filepath)
    return StudentAnalyzer(df, score_threshold, attendance_threshold)


if __name__ == "__main__":
    # Demo with generated data
    from data_generator import generate_sample_data
    
    df = generate_sample_data(30, seed=42)
    analyzer = StudentAnalyzer(df)
    print(analyzer.get_cli_report())
