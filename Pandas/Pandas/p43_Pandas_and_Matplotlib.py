# Complete Example Using Pandas + Matplotlib
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha"],
    "Marks": [85, 72, 91, 68, 78]
}

df = pd.DataFrame(data)

plt.bar(df["Name"], df["Marks"])

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks")

plt.show()


