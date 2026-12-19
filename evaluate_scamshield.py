
import pandas as pd
from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from models.scam_detector import predict_message

# File locations
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "scam_test_cases.csv"

print("=" * 55)
print("          SCAMSHIELD AI - MODEL EVALUATION")
print("=" * 55)

# 1. Check dataset
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}\n"
        "Please save scam_test_cases.csv inside the data folder."
    )

df = pd.read_csv(DATA_PATH)

required_columns = ["message", "label"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

df = df.dropna(subset=required_columns)
df["label"] = df["label"].astype(str).str.strip().str.lower()

# 2. Convert expected labels
label_mapping = {
    "scam": "Suspicious",
    "suspicious": "Suspicious",
    "legitimate": "Legitimate",
    "legit": "Legitimate"
}

df["expected"] = df["label"].map(label_mapping)

if df["expected"].isna().any():
    invalid = df.loc[df["expected"].isna(), "label"].unique()
    raise ValueError(f"Unknown labels found: {invalid}")

# 3. Run model predictions
predictions = []

print(f"\nEvaluating {len(df)} test messages...\n")

for _, row in df.iterrows():
    result = predict_message(str(row["message"]))
    predictions.append(result["prediction"])

df["predicted"] = predictions

# 4. Calculate evaluation metrics
y_true = df["expected"]
y_pred = df["predicted"]

accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(
    y_true, y_pred, pos_label="Suspicious", zero_division=0
)
recall = recall_score(
    y_true, y_pred, pos_label="Suspicious", zero_division=0
)
f1 = f1_score(
    y_true, y_pred, pos_label="Suspicious", zero_division=0
)

print("\n========== EVALUATION RESULTS ==========")
print(f"Total test messages : {len(df)}")
print(f"Accuracy            : {accuracy:.2%}")
print(f"Precision           : {precision:.2%}")
print(f"Recall              : {recall:.2%}")
print(f"F1 Score            : {f1:.2%}")

# 5. Detailed report
print("\n========== CLASSIFICATION REPORT ==========")
print(classification_report(
    y_true,
    y_pred,
    labels=["Legitimate", "Suspicious"],
    zero_division=0
))

# 6. Confusion matrix
print("========== CONFUSION MATRIX ==========")
print("Rows = Actual | Columns = Predicted")
print(confusion_matrix(
    y_true,
    y_pred,
    labels=["Legitimate", "Suspicious"]
))

# 7. Show incorrect predictions
incorrect = df[df["expected"] != df["predicted"]]

print("\n========== INCORRECT PREDICTIONS ==========")
if incorrect.empty:
    print("No incorrect predictions!")
else:
    for _, row in incorrect.iterrows():
        print("\nMessage:", row["message"])
        print("Expected:", row["expected"])
        print("Predicted:", row["predicted"])

# 8. Save detailed results
output_path = BASE_DIR / "evaluation_results.csv"
df.to_csv(output_path, index=False)

print("\nDetailed results saved to:", output_path)
print("\nEvaluation completed.")
