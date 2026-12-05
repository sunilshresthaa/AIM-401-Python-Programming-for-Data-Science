"""
PulseCare Health Systems - Patient Monitoring Analysis
Loads the sensor dataset, checks for missing values, filters high risk
groups, and summarizes the data by predicted disease.
"""

from pathlib import Path

import numpy as np
import pandas as pd

# The CSV file must be in the same folder as this script
DATA_FILE = Path(__file__).parent / "Synthetic_patient-HealthCare-Monitoring_dataset.csv"

# Column names used in the analysis
FALL = "Fall Detection"
SPO2 = "SpO2 Level (%)"
HEART_ALERT = "Heart Rate Alert"
DISEASE = "Predicted Disease"
HEART_RATE = "Heart Rate (bpm)"
TEMP = "Body Temperature (°C)"


def load_data(path):
    """Read the CSV file into a DataFrame."""
    return pd.read_csv(path)


def inspect_data(df):
    """Task 1: show the first rows, the shape, and missing values."""
    print("=== TASK 1: Dataset inspection ===")
    print("\nFirst 5 records:")
    print(df.head(5).to_string())

    rows, columns = df.shape
    print(f"\nTotal rows: {rows}")
    print(f"Total columns: {columns}")

    print("\nMissing values per column:")
    print(df.isna().sum().to_string())
    print(f"\nTotal missing values: {df.isna().sum().sum()}")


def find_high_risk(df):
    """Task 2: count falls, low oxygen readings, and abnormal heart rates."""
    print("\n=== TASK 2: High risk patients ===")

    fall_cases = df[df[FALL] == "Yes"]
    print(f"Patients who experienced a fall: {len(fall_cases)}")

    low_oxygen = df[df[SPO2] < 90]
    print(f"Records with SpO2 below 90%: {len(low_oxygen)}")

    abnormal_hr = df[df[HEART_ALERT] == "ABNORMAL"]
    print(f"Patients with an ABNORMAL heart rate alert: {len(abnormal_hr)}")


def add_fever_status(df):
    """Add a Fever_Status column: 'Fever' above 37.5 C, otherwise 'Normal'."""
    df["Fever_Status"] = np.where(df[TEMP] > 37.5, "Fever", "Normal")
    return df


def summarize_by_disease(df):
    """Task 3: group by disease, add Fever_Status, and count patients."""
    print("\n=== TASK 3: Summary by Predicted Disease ===")

    averages = df.groupby(DISEASE)[[HEART_RATE, TEMP]].mean().round(2)
    print("\nAverage heart rate and body temperature per disease:")
    print(averages.to_string())

    df = add_fever_status(df)
    print("\nFirst 5 rows with the new Fever_Status column:")
    print(df[[TEMP, "Fever_Status"]].head(5).to_string())

    fever_total = (df["Fever_Status"] == "Fever").sum()
    print(f"\nTotal patients with a Fever: {fever_total}")

    print("\nTotal patients per Predicted Disease:")
    print(df[DISEASE].value_counts().to_string())


def main():
    df = load_data(DATA_FILE)
    inspect_data(df)
    find_high_risk(df)
    summarize_by_disease(df)


if __name__ == "__main__":
    main()
