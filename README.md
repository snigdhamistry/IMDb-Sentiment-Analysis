# Mini SLM - IMDb Sentiment Analysis

A small and lightweight NLP project that analyzes the sentiment of IMDb movie reviews and classifies them as **Positive** or **Negative**.

This project was created as a simple demonstration of how a text-based machine learning model can learn sentiment patterns from movie reviews and make predictions on new text.

---

## Project Overview

The main goal of this project is to build a small sentiment analysis system using the IMDb Movie Reviews dataset.

The system takes a movie review as input:

```text
"The movie was fantastic."
```

and predicts its sentiment:

```text
Positive
```

Similarly:

```text
"The movie was terrible and boring."
```

may be classified as:

```text
Negative
```

---

## Objectives

The objectives of this project are:

- Build a small NLP-based sentiment analysis model.
- Use IMDb movie reviews as the training dataset.
- Convert text into numerical features using TF-IDF.
- Train a Logistic Regression classification model.
- Evaluate the model using test data.
- Test the model with new user-provided reviews.
- Save the trained model so it can be used without retraining.
- Create a simple Python application for making predictions.

---

## Dataset

The project uses the **IMDb Dataset of 50K Movie Reviews**.

The dataset contains two main columns:

| Column | Description |
|---|---|
| `review` | Text of the movie review |
| `sentiment` | Positive or Negative sentiment |

The original dataset contains approximately **50,000 movie reviews**, with positive and negative reviews.

Two experiments were performed:

- A smaller model using **10,000 reviews**
- A final model using the **full 50,000 reviews**

The **50,000-review model** is used as the final model for the application.

---

## How the Model Works

The project uses a simple NLP pipeline:

```text
IMDb Movie Reviews
        ↓
Data Preparation
        ↓
Train/Test Split
        ↓
TF-IDF Vectorization
        ↓
Logistic Regression
        ↓
Model Evaluation
        ↓
Saved Model
        ↓
User Input
        ↓
Positive / Negative
```

### 1. TF-IDF

Text cannot be directly given to the machine learning model.

TF-IDF (Term Frequency-Inverse Document Frequency) converts the movie reviews into numerical feature vectors.

For example:

```text
"The movie was fantastic"
```

is converted into numerical values that the model can process.

The project uses `TfidfVectorizer` from Scikit-learn.

---

### 2. Logistic Regression

After converting the reviews into numerical features, Logistic Regression is used as the sentiment classifier.

The model learns patterns associated with:

```text
Positive reviews → 1
Negative reviews → 0
```

After training, it can predict the sentiment of previously unseen text.

---

## Project Structure

```text
Mini_SLM_Sentiment/
│
├── data/
│   └── IMDB Dataset.csv
│
├── model/
│   ├── sentiment_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── Mini_SLM_Sentiment_Analysis.ipynb
│
├── main.py
│
└── README.md
```

### File Description

#### `data/`

Contains the IMDb movie review dataset used for training and testing.

#### `model/sentiment_model.pkl`

Contains the trained Logistic Regression model.

#### `model/tfidf_vectorizer.pkl`

Contains the trained TF-IDF vectorizer required to convert new text into the same numerical format used during training.

#### `Mini_SLM_Sentiment_Analysis.ipynb`

The Jupyter Notebook containing the complete development process, including:

- Dataset loading
- Data preparation
- Train/test splitting
- TF-IDF processing
- Model training
- Predictions
- Accuracy evaluation
- Classification report
- Confusion matrix
- Custom testing

#### `main.py`

A simple Python application that loads the saved model and allows the user to enter movie reviews and receive sentiment predictions.

#### `README.md`

Project documentation.

---

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Scikit-learn
- Joblib

### Main Techniques

- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Logistic Regression
- Binary Sentiment Classification

---

## Requirements

Make sure Python is installed.

Install the required libraries using:

```bash
pip install pandas numpy scikit-learn joblib
```

---

## How to Run the Project

### Step 1 — download the project

Place the complete project folder on your computer.

### Step 2 — Install dependencies

Open a terminal inside the project folder and run:

```bash
pip install pandas numpy scikit-learn joblib
```

### Step 3 — Run the application

Run:

```bash
python main.py
```

You should see:

```text
===================================
     Mini SLM Sentiment Analyzer
===================================
Type 'exit' to quit.

Enter a movie review:
```

### Step 4 — Enter a review

For example:

```text
Enter a movie review: The movie was fantastic.
```

The application will return:

```text
Sentiment: Positive
```

Another example:

```text
Enter a movie review: This movie was terrible and boring.
```

Output:

```text
Sentiment: Negative
```

### Step 5 — Exit

Type:

```text
exit
```

to close the application.

---

## Model Evaluation

The model was evaluated using a separate test set that was not used during training.

The project uses:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

The detailed evaluation results are available in:

```text
Mini_SLM_Sentiment_Analysis.ipynb
```

### Accuracy

The exact accuracy obtained during training and testing can be viewed in the Jupyter Notebook.

---

## Example Predictions

### Example 1

**Input:**

```text
The movie was fantastic.
```

**Expected/Predicted:**

```text
Positive
```

### Example 2

**Input:**

```text
I really enjoyed this movie.
```

**Expected/Predicted:**

```text
Positive
```

### Example 3

**Input:**

```text
The movie was boring and disappointing.
```

**Expected/Predicted:**

```text
Negative
```

### Example 4

**Input:**

```text
I hated this movie.
```

**Expected/Predicted:**

```text
Negative
```

---



## Saved Model

After training, the model and TF-IDF vectorizer are saved using Joblib.

```text
sentiment_model.pkl
tfidf_vectorizer.pkl
```

This means the application does not need to train the model every time it is started.

Instead:

```text
Saved Model
     ↓
Load Model
     ↓
User Input
     ↓
Prediction
```

---

## Limitations

This is a small educational NLP project and has several limitations:

- It only performs binary sentiment classification.
- It is designed specifically around movie-review sentiment.
- It may make incorrect predictions for unusual or ambiguous sentences.
- Sarcasm and complex language may be difficult to classify.
- It is not designed to understand general world knowledge.
- It is a lightweight model and is not intended to compete with large language models.

---

## Future Improvements

Possible future improvements include:

- Building a simple web interface.
- Adding a confidence score.
- Supporting more sentiment categories.
- Trying other machine learning algorithms.
- Experimenting with neural networks.
- Adding a next-word prediction component.
- Deploying the application as a web service.

---

## Conclusion

This project demonstrates a simple end-to-end NLP workflow for sentiment analysis.

A movie review is converted into numerical features using TF-IDF, classified using Logistic Regression, evaluated using test data, and finally used through a simple Python application.

The project shows how a relatively small machine learning system can process natural language and make useful predictions without requiring a large Transformer-based model.

---

## 👨‍💻 Project Type

**Small Language Model / NLP Mini Project**

**Task:** Sentiment Analysis

**Dataset:** IMDb Dataset of 50K Movie Reviews

**Final Model:** Logistic Regression with TF-IDF features

**Output:** Positive / Negative