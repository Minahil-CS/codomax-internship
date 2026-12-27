"""Amazon review sentiment classifier: TF-IDF + Logistic Regression."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

URL = "https://raw.githubusercontent.com/pycaret/pycaret/master/datasets/amazon.csv"

df = pd.read_csv(URL).dropna().drop_duplicates()
X_train, X_test, y_train, y_test = train_test_split(
    df["reviewText"], df["Positive"], test_size=0.2, random_state=42,
    stratify=df["Positive"])

model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), min_df=2),
    LogisticRegression(max_iter=1000, class_weight="balanced"))
model.fit(X_train, y_train)
pred = model.predict(X_test)

print(f"Reviews: {len(df)}")
print(f"Accuracy: {accuracy_score(y_test, pred):.3f}")
print(f"F1-score (positive): {f1_score(y_test, pred):.3f}")
print(classification_report(y_test, pred, target_names=["Negative", "Positive"]))


def predict(text):
    return "Positive" if model.predict([text])[0] == 1 else "Negative"


if __name__ == "__main__":
    while True:
        try:
            review = input("Type a review (blank to quit): ").strip()
        except EOFError:
            break
        if not review:
            break
        print("->", predict(review))
