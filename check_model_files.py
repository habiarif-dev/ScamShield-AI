
import joblib
from pathlib import Path

files = [
    Path("models/model.joblib"),
    Path("models/vectorizer.joblib")
]

for file in files:
    print(f"\nChecking: {file}")
    print("Exists:", file.exists())
    print("Size:", file.stat().st_size if file.exists() else "Missing")

    try:
        obj = joblib.load(file)
        print("Status: LOADED SUCCESSFULLY")
        print("Object type:", type(obj))

    except Exception as error:
        print("Status: FAILED")
        print("Error:", repr(error))