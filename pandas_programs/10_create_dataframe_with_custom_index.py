
import pandas as pd
data = {'Subject': ['Maths', 'Science', 'English'], 'Marks': [88, 91, 84]}
df = pd.DataFrame(data, index=['Student A', 'Student B', 'Student C'])
print(df)