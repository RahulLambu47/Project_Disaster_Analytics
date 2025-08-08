import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mysql.connector

# Dictionary of SQL queries
sql_queries = {
    1: """SELECT event_type, COUNT(*) AS event_count
          FROM canadian_disasters
          GROUP BY event_type
          ORDER BY event_count DESC
          LIMIT 10;""",

    2: """SELECT event_type, SUM(estimated_total_cost) AS total_cost
          FROM canadian_disasters
          GROUP BY event_type
          ORDER BY total_cost DESC
          LIMIT 10;""",

    3: """SELECT YEAR(event_start_date) AS year, COUNT(*) AS event_count
          FROM canadian_disasters
          WHERE event_start_date IS NOT NULL
          GROUP BY year
          ORDER BY year;""",

    4: """SELECT fatalities, injured_infected, evacuated, estimated_total_cost,
                 normalized_total_cost, federal_dfaa_payments, provincial_dfaa_payments,
                 provincial_department_payments, municipal_costs, ogd_costs,
                 insurance_payments, ngo_payments, utility_people_affected, magnitude
          FROM canadian_disasters;""",

    5: """SELECT estimated_total_cost, fatalities
          FROM canadian_disasters
          WHERE estimated_total_cost IS NOT NULL AND fatalities IS NOT NULL;""",

    6: """SELECT place, COUNT(*) AS event_count
          FROM canadian_disasters
          GROUP BY place
          ORDER BY event_count DESC
          LIMIT 10;""",

    7: """SELECT event_type, AVG(fatalities) AS avg_fatalities
          FROM canadian_disasters
          GROUP BY event_type
          ORDER BY avg_fatalities DESC
          LIMIT 10;""",

    8: """SELECT event_category, COUNT(*) AS event_count
          FROM canadian_disasters
          GROUP BY event_category
          ORDER BY event_count DESC;""",

    9: """SELECT MONTH(event_start_date) AS month, COUNT(*) AS event_count
          FROM canadian_disasters
          WHERE event_start_date IS NOT NULL
          GROUP BY month
          ORDER BY month;""",

    10: """SELECT event_type, SUM(evacuated) AS total_evacuated
           FROM canadian_disasters
           GROUP BY event_type
           ORDER BY total_evacuated DESC
           LIMIT 10;"""
}

# Fetch data from MySQL
def fetch_data(choice):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Root",  
        database="disasterdb1"
    )
    query = sql_queries.get(choice)
    if query:
        df = pd.read_sql(query, conn)
        conn.close()
        return df
    else:
        print("Invalid choice!")
        return None

# Plotting based on selected chart
def plot_chart(choice, df):
    if choice == 1:
        sns.barplot(y='event_type', x='event_count', data=df)
        plt.title("Top 10 Most Frequent Disaster Types")
        plt.xlabel("Number of Events")
        plt.tight_layout()
    elif choice == 2:
        sns.barplot(x='event_type', y='total_cost', data=df)
        plt.title("Top 10 Disaster Types by Estimated Cost")
        plt.ylabel("Total Estimated Cost ($)")
        plt.xticks(rotation=45)
        plt.tight_layout()
    elif choice == 3:
        plt.plot(df['year'], df['event_count'], marker='o')
        plt.title("Number of Disasters Per Year")
        plt.xlabel("Year")
        plt.ylabel("Events")
        plt.grid(True)
    elif choice == 4:
        sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
        plt.title("Correlation Heatmap")
    elif choice == 5:
        sns.scatterplot(data=df, x='estimated_total_cost', y='fatalities')
        plt.title("Fatalities vs. Estimated Cost")
    elif choice == 6:
        sns.barplot(y='place', x='event_count', data=df)
        plt.title("Top 10 Places with Most Disasters")
    elif choice == 7:
        sns.barplot(y='event_type', x='avg_fatalities', data=df)
        plt.title("Average Fatalities per Disaster Type")
    elif choice == 8:
        sns.barplot(x='event_category', y='event_count', data=df)
        plt.title("Disaster Count by Category")
        plt.xticks(rotation=45)
    elif choice == 9:
        plt.plot(df['month'], df['event_count'], marker='o')
        plt.title("Disasters Per Month")
        plt.xlabel("Month")
    elif choice == 10:
        sns.barplot(y='event_type', x='total_evacuated', data=df)
        plt.title("Top 10 Disaster Types by Evacuations")

    plt.tight_layout()
    plt.show()



print("Choose a visualization:\n")
print("1. Top 10 Most Frequent Disaster Types")
print("2. Top 10 Disaster Types by Estimated Cost")
print("3. Number of Disasters Per Year")
print("4. Correlation Heatmap of Numerical Features")
print("5. Fatalities vs Estimated Total Cost")
print("6. Top 10 Places with Most Disasters")
print("7. Average Fatalities per Disaster Type")
print("8. Disaster Count by Category")
print("9. Number of Disasters Per Month")
print("10. Top 10 Disaster Types by Total Evacuations")

choice = int(input("\nEnter chart number (1 to 10): "))
df = fetch_data(choice)

if df is not None:
    print("\n📄 Query Results (Top 5 Rows):\n")
    print(df)
    plot_chart(choice, df)
