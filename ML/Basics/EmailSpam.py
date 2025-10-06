#Email Spam Detection (Text Classification)
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample emails and labels
emails = ["Win a free iPhone now!", "Meeting at 10am", "Limited offer just for you", "Lunch with friends"]
labels = ["spam", "ham", "spam", "ham"]

# Convert text to numeric features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

# Train model
model = MultinomialNB()
model.fit(X, labels)

# Predict new email
new_email = ["Win a free iPhone!"]
X_new = vectorizer.transform(new_email)
prediction = model.predict(X_new)
print("Prediction:", prediction[0])
