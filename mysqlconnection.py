import pandas as pd
import mysql.connector

# Load the cleaned CDD data
df = pd.read_csv("cleaned_cdd123.csv")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",      # 🔁 Replace with your MySQL username
    password="Root",  # 🔁 Replace with your MySQL password
    database="disasterdb1"      # 🔁 Replace with your target database
)
cursor = conn.cursor()

# Insert query for the canadian_disasters table
insert_query = """
INSERT INTO canadian_disasters(
    event_category, event_group, event_subgroup, event_type, place,
    event_start_date, comments, fatalities, injured___infected,
    evacuated, estimated_total_cost, normalized_total_cost,event_end_date, federal_dfaa_payments,
    provincial_dfaa_payments, provincial_department_payments, municipal_costs,
    ogd_costs, insurance_payments, ngo_payments, utility_people_affected, magnitude
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Insert rows one by one
for _, row in df.iterrows():
    cursor.execute(insert_query, (
        row['event_category'], row['event_group'], row['event_subgroup'], row['event_type'], row['place'],
        row['event_start_date'], row['comments'], float(row['fatalities']),
        float(row['injured___infected']), float(row['evacuated']), float(row['estimated_total_cost']),
        float(row['normalized_total_cost']),row['event_end_date'], float(row['federal_dfaa_payments']),
        float(row['provincial_dfaa_payments']), float(row['provincial_department_payments']),
        float(row['municipal_costs']), float(row['ogd_costs']), float(row['insurance_payments']),
        float(row['ngo_payments']), float(row['utility_-_people_affected']), float(row['magnitude'])
    ))

# data = [tuple(row) for row in df.itertuples(index=False)]

# # Use executemany for batch insert
# cursor.executemany(insert_query, data)

conn.commit()
cursor.close()
conn.close()

print("✅ All disaster records inserted into MySQL successfully!")
