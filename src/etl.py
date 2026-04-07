import pandas as pd
import sqlite3

# Load data
df = pd.read_csv('../data/student_data.csv')

print("🔹 Original Data:\n")
print(df)

# ---------------------------
# Data Cleaning
# ---------------------------

# Fill missing values
df['age'].fillna(df['age'].mean(), inplace=True)
df['marks'].fillna(df['marks'].mean(), inplace=True)
df['city'].fillna("Unknown", inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

print("\n🔹 Cleaned Data:\n")
print(df)

# ---------------------------
# Data Transformation
# ---------------------------

# Create new column (example)
df['grade'] = df['marks'].apply(lambda x: 'A' if x >= 85 else 'B')

# ---------------------------
# Load to Database
# ---------------------------

conn = sqlite3.connect('../output/students.db')

df.to_sql('students', conn, if_exists='replace', index=False)

print("\n✅ Data successfully stored in database!")

conn.close()