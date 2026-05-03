# !pip install scikit-learn
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
# Create dataset
data = pd.DataFrame({
'tweet': [
"I love this product",
"This is worst experience",
"Very happy with service",
"I hate this",
"Awesome and amazing",
"Bad quality"
],
'label': ['positive','negative','positive','negative','positive','negative']
})
# Features and labels
X = data['tweet']
y = data['label']
# Convert text → numbers
vectorizer = TfidfVectorizer()
X_vector = vectorizer.fit_transform(X)
# Split data
X_train, X_test, y_train, y_test = train_test_split(X_vector, y, test_size=0.2, random_state=42)
# Train SVM
model = SVC(kernel='linear')
model.fit(X_train, y_train)
# Predict
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
# Test with new tweet
sample = vectorizer.transform(["I really love this"])
print("Prediction:", model.predict(sample))