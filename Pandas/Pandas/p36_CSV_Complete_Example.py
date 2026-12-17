
import pandas as pd

# Reading CSV file
df = pd.read_csv("students.csv")

print("Student Data:")
print(df)

# Value Counts
print("\nNumber of students from each city:")
print(df["City"].value_counts())

# Membership
print("\nStudents from Pune:")
print(df[df["City"].isin(["Pune"])])

# Multiple membership
print("\nStudents from Pune and Solapur:")
print(df[df["City"].isin(["Pune", "Solapur"])])

# Writing DataFrame to CSV
df.to_csv("new_students.csv", index=False)

print("\nData saved successfully.")


