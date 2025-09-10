# Email Spam Detection with Machine Learning

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Step 1: Load dataset
data = pd.read_csv("spam.csv", encoding="latin-1")

# Step 2: Clean dataset (remove unnecessary columns if present)
data = data[['v1', 'v2']]
data.columns = ['label', 'message']

# Step 3: Encode labels (ham=0, spam=1)
data['label'] = data['label'].map({'ham':0, 'spam':1})

print("Dataset shape:", data.shape)
print(data.head())

# Step 4: Train-test split
X = data['message']
y = data['label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 5: Text Vectorization using TF-IDF
vectorizer = TfidfVectorizer(stop_words="english", max_features=3000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Step 6: Model training (Naive Bayes)
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Step 7: Predictions
y_pred = model.predict(X_test_vec)

# Step 8: Evaluation
print("\n Accuracy:", accuracy_score(y_test, y_pred))
print("\n Classification Report:\n", classification_report(y_test, y_pred))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=["Ham","Spam"], yticklabels=["Ham","Spam"])
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# Step 9: Test with new messages
test_emails = [
    "Congratulations! You've won a $1000 Walmart gift card. Click here to claim.",
    "Hi John, let's have a meeting tomorrow at 10 AM."
]

test_vec = vectorizer.transform(test_emails)
predictions = model.predict(test_vec)

for msg, pred in zip(test_emails, predictions):
    print(f"\nEmail: {msg}\nPrediction: {'Spam' if pred==1 else 'Ham'}")
