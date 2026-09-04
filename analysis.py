import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
data = pd.read_csv("students.csv")

# Total marks
data['Total'] = data[['Maths', 'Science', 'English']].sum(axis=1)

# Grade system
def grade(marks):
    if marks >= 240:
        return 'A'
    elif marks >= 180:
        return 'B'
    else:
        return 'C'

data['Grade'] = data['Total'].apply(grade)

# Ranking
data = data.sort_values(by='Total', ascending=False)

print("\n🏆 Student Rankings:")
print(data[['Name', 'Total', 'Grade']])

# Weak students
weak = data[(data['Total'] < 180) & (data['Attendance'] < 75)]
print("\n⚠️ Weak Students:")
print(weak[['Name', 'Total', 'Attendance']])

# Visualization
plt.figure(figsize=(8,5))
plt.bar(data['Name'], data['Total'])
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.show()

# Heatmap
sns.heatmap(data.corr(), annot=True)
plt.show()