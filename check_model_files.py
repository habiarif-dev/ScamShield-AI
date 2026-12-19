import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

files = [
    BASE_DIR / "models" / "model.joblib",
    BASE_DIR / "models" / "vectorizer.joblib"
]

for file in files:
    print(f"\nChecking: {file}")
    print("Exists:", file.exists())

    if not file.exists():
        print("Status: FILE NOT FOUND")
        continue

    print("Size:", file.stat().st_size)

    try:
        obj = joblib.load(file)
        print("Status: LOADED SUCCESSFULLY")
        print("Object type:", type(obj))
    except Exception as error:
        print("Status: FAILED")
        print("Error:", repr(error))