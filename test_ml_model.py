
import traceback
from pathlib import Path

print("Checking model files...")

print("Model exists:", Path("models/model.joblib").exists())
print("Vectorizer exists:", Path("models/vectorizer.joblib").exists())
print("Detector exists:", Path("models/scam_detector.py").exists())

print("\nImporting ML detector...")

try:
    from models.scam_detector import predict_message
    print("Import successful!")

    message = "Congratulations! You have won a prize. Send your bank details to claim it."

    print("\nTesting prediction...")
    result = predict_message(message)

    print("\nPrediction result:")
    print(result)

except Exception:
    print("\nFULL ERROR DETAILS:")
    traceback.print_exc()
