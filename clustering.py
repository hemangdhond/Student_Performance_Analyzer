import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = pd.read_csv("students.csv")
data['Total'] = data[['Maths', 'Science', 'English']].sum(axis=1)

kmeans = KMeans(n_clusters=3)
data['Cluster'] = kmeans.fit_predict(data[['Total']])

# Plot
plt.scatter(data['StudyHours'], data['Total'], c=data['Cluster'])
plt.xlabel("Study Hours")
plt.ylabel("Total Marks")
plt.title("Student Clusters")
plt.show()