from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model.joblib"
VECTORIZER_PATH = ROOT / "vectorizer.joblib"
MODEL_INFO = {
    "name": "ScamShield AI TF-IDF + Logistic Regression",
    "version": "0.1.0",
    "algorithm": "LogisticRegression",
    "features": "word-level TF-IDF unigrams and bigrams",
    "labels": ["Legitimate", "Suspicious"],
    "limitations": "Text-only screening. A prediction is not proof that a message is fraudulent."
}

class ScamDetector:
    def __init__(self, model_path=MODEL_PATH, vectorizer_path=VECTORIZER_PATH):
        if not Path(model_path).exists() or not Path(vectorizer_path).exists():
            raise FileNotFoundError("Model files not found. Run the training notebook first.")
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)

    def predict(self, message: str) -> dict:
        if not isinstance(message, str) or not message.strip():
            raise ValueError("message must be a non-empty string")
        features = self.vectorizer.transform([message.strip()])
        label = self.model.predict(features)[0]
        probs = self.model.predict_proba(features)[0]
        probability = {str(c): float(p) for c,p in zip(self.model.classes_, probs)}
        return {
            "prediction": "Suspicious" if label == "suspicious" else "Legitimate",
            "confidence": round(float(max(probs)), 4),
            "probabilities": probability,
            "suspicious_score": round(float(probability.get("suspicious", 0.0)), 4),
            "model_info": MODEL_INFO.copy(),
            "disclaimer": "This is a text-pattern estimate, not proof of fraud. Verify requests through official channels."
        }

_default_detector = None
def predict_message(message: str) -> dict:
    global _default_detector
    if _default_detector is None:
         _default_detector = ScamDetector()
    return _default_detector.predict(message)
