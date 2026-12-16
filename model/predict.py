import pickle
import re
from pathlib import Path

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

MODEL_DIR = Path(__file__).resolve().parent
ARTIFACT_DIR = MODEL_DIR / "model"

with (ARTIFACT_DIR / "tokanizer.pkl").open("rb") as file:
    tokenizer = pickle.load(file)

sentiment_analysis = load_model(ARTIFACT_DIR / "sentiment_model.keras")


def predict_sentiment(review_text: str):
    max_length = 200
    text = review_text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)

    sequence = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(sequence, maxlen=max_length)

    prediction = float(sentiment_analysis.predict(padded, verbose=0)[0][0])
    sentiment = "Positive" if prediction >= 0.5 else "Negative"
    return f"{sentiment} (Probability: {prediction:.2f})"

