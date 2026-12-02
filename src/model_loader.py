import joblib
from pathlib import Path


MODEL_DIR = Path(__file__).resolve().parent.parent / "models"


def load_model():

    model_path = MODEL_DIR / "spam_classifier.joblib"
    threshold_path = MODEL_DIR / "threshold.joblib"

    if not model_path.exists() or not threshold_path.exists():
        raise FileNotFoundError("Required model files are missing.")

    try:
        model = joblib.load(model_path)
        threshold = joblib.load(threshold_path)
    except Exception as error:
        raise RuntimeError("Model loading failed.") from error

    return model, threshold

