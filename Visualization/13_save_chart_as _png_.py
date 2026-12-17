import matplotlib.pyplot as plt
import pandas as pd

subject=["Math","Science","English","Computer"]
marks=[82,76,88,95]
plt.bar(subject,marks)
plt.title("Subject wise marks ")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("subject_marks_chart.png", dpi=150)
print("chart saved ")
plt.show()