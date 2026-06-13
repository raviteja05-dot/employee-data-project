import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("employee_data.csv")

print("Original Data")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing names
df["Name"] = df["Name"].fillna("Unknown")

# Fill missing salary with average
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

print("\nCleaned Data")
print(df)

# Save cleaned file
df.to_csv("cleaned_employee_data.csv", index=False)

# Department-wise salary report
report = df.groupby("Department")["Salary"].mean()

print("\nDepartment Salary Report")
print(report)

# Visualization
report.plot(kind="bar")
plt.title("Average Salary by Department")
plt.ylabel("Salary")
plt.xlabel("Department")
plt.tight_layout()
plt.savefig("salary_report.png")
plt.show()