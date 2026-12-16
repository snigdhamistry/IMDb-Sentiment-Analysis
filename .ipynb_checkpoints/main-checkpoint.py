import joblib

# Load trained model and TF-IDF vectorizer
model = joblib.load("model/sentiment_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")


def predict_sentiment(text):
    # Convert text into TF-IDF features
    text_tfidf = vectorizer.transform([text])

    # Predict sentiment
    prediction = model.predict(text_tfidf)[0]

    if prediction == 1:
        return "Positive"
    else:
        return "Negative"


print("===================================")
print("     Mini SLM Sentiment Analyzer")
print("===================================")
print("Type 'exit' to quit.\n")


while True:
    text = input("Enter a movie review: ")

    if text.lower() == "exit":
        print("Goodbye!")
        break

    result = predict_sentiment(text)

    print("Sentiment:", result)
    print()
