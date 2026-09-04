import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("students.csv")
data['Total'] = data[['Maths', 'Science', 'English']].sum(axis=1)

# Features & target
X = data[['StudyHours', 'Attendance']]
y = data['Total']

model = LinearRegression()
model.fit(X, y)

# Example prediction
study_hours = 4
attendance = 85

predicted = model.predict([[study_hours, attendance]])

print(f"\n📈 Predicted Marks: {predicted[0]:.2f}")