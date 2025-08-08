

import pandas as pd
import numpy as np

file_path = "CDD.csv"

try:
    # Step 1: Load dataset
    df = pd.read_csv(file_path, sep='\t')
    print("Dataset loaded successfully!")

    # Step 2: Normalize column names
    df.columns = [col.strip().lower().replace(" ", "_").replace("/", "_") for col in df.columns]

    print("\nOriginal Data (First 5 rows):")
    print(df.head())

    # Step 3: Remove duplicate records
    df.drop_duplicates(inplace=True)

    # Step 4: Replace placeholder/invalid values with NaN
    replace_cols = ['fatalities', 'injured___infected', 'evacuated',
                    'estimated_total_cost', 'utility_-_people_affected', 'magnitude']
    
    for col in replace_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Step 5: Handle missing values
    for col in ['event_category', 'event_type', 'place']:
        if col in df.columns:
            mode_val = df[col].mode()[0]
            df[col].fillna(mode_val, inplace=True)
            print(f"Filled missing values in '{col}' with mode: {mode_val}")

    # Step 6: Convert date columns
    df['event_start_date'] = pd.to_datetime(df['event_start_date'], errors='coerce')
    df['event_end_date'] = pd.to_datetime(df['event_end_date'], errors='coerce')

    # Step 7: Drop rows missing critical fields
    df.dropna(subset=['event_start_date', 'event_type', 'fatalities'], inplace=True)

    # Step 8: Filter out invalid or unrealistic values
    df = df[df['fatalities'] >= 0]
    df = df[df['estimated_total_cost'] >= 0]
    df = df[df['event_start_date'].dt.year <= 2025]

    df.fillna(0, inplace=True)


    print("\nCleaned Data (First 5 rows):")
    print(df.head())

    # Step 9: Save cleaned data
    cleaned_file = "cleaned_cdd123.csv"
    df.to_csv(cleaned_file, index=False)
    print(f"\nCleaned dataset saved as '{cleaned_file}'.")

except FileNotFoundError:
    print(f"Error: File '{file_path}' not found.")
except pd.errors.EmptyDataError:
    print(f"Error: File '{file_path}' is empty or unreadable.")
except pd.errors.ParserError:
    print(f"Error: File '{file_path}' has parsing issues.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
