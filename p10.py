# !pip install scikit-learn matplotlib
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
# Create dataset
data = pd.DataFrame({
'Annual_Income': [40000,50000,20000,80000,90000,30000,100000,25000],
'Spending_Score': [60,65,30,80,85,40,90,35]
})
X = data[['Annual_Income','Spending_Score']]
# Apply KMeans
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X)
# Add cluster labels
data['Cluster'] = kmeans.labels_
print(data)
# Plot
plt.scatter(X['Annual_Income'], X['Spending_Score'], c=kmeans.labels_)
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()