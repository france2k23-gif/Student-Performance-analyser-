import pandas as pd
import numpy as np
import os

FIRST_NAMES = [
    "Emma", "Liam", "Olivia", "Noah", "Ava", "Ethan", "Sophia", "Mason",
    "Isabella", "William", "Mia", "James", "Charlotte", "Benjamin", "Amelia",
    "Lucas", "Harper", "Henry", "Evelyn", "Alexander", "Abigail", "Michael",
    "Emily", "Daniel", "Elizabeth", "Jacob", "Sofia", "Logan", "Avery", "Jackson"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
    "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
    "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"
]


def generate_sample_data(num_students: int = 30, seed: int = None) -> pd.DataFrame:
    """
    Generate sample student performance data.
    
    Args:
        num_students: Number of student records to generate
        seed: Random seed for reproducibility
    
    Returns:
        DataFrame with student performance data
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Generate unique names
    names = []
    used_names = set()
    while len(names) < num_students:
        name = f"{np.random.choice(FIRST_NAMES)} {np.random.choice(LAST_NAMES)}"
        if name not in used_names:
            names.append(name)
            used_names.add(name)
    
    # Generate student IDs
    student_ids = [f"S{str(i+1).zfill(3)}" for i in range(num_students)]
    
    # Generate scores with realistic distribution
    # Most students perform averagely, with some high and low performers
    math_scores = np.clip(
        np.random.normal(70, 15, num_students).astype(int),
        0, 100
    )
    science_scores = np.clip(
        np.random.normal(72, 14, num_students).astype(int),
        0, 100
    )
    
    # Attendance rates - most students have good attendance
    attendance_rates = np.clip(
        np.random.normal(85, 12, num_students).astype(int),
        0, 100
    )
    
    # Create DataFrame
    df = pd.DataFrame({
        'Student_ID': student_ids,
        'Name': names,
        'Math_Score': math_scores,
        'Science_Score': science_scores,
        'Attendance_Rate': attendance_rates
    })
    
    return df


def save_to_csv(df: pd.DataFrame, filepath: str) -> str:
    """
    Save DataFrame to CSV file.
    
    Args:
        df: DataFrame to save
        filepath: Path to save the CSV
    
    Returns:
        Absolute path to saved file
    """
    df.to_csv(filepath, index=False)
    return os.path.abspath(filepath)


def get_sample_csv_path() -> str:
    """Get the default path for sample CSV file."""
    return os.path.join(os.path.dirname(__file__), 'students.csv')


if __name__ == "__main__":
    # Generate and save sample data when run directly
    df = generate_sample_data(30, seed=42)
    filepath = save_to_csv(df, get_sample_csv_path())
    print(f"Sample data saved to: {filepath}")
    print(f"\nGenerated {len(df)} student records:")
    print(df.head(10))
