import pytest
from src.model_loader import load_model

def test_load_model():

    model, threshold = load_model()

    assert model is not None
    assert threshold == -0.20
    assert hasattr(model, "decision_function")



def test_missing_model_files(monkeypatch, tmp_path):

    monkeypatch.setattr(
        "src.model_loader.MODEL_DIR",
        tmp_path
    )

    with pytest.raises(FileNotFoundError):
        load_model()


def test_corrupted_model_file(monkeypatch, tmp_path):

    monkeypatch.setattr(
        "src.model_loader.MODEL_DIR",
        tmp_path
    )

    (tmp_path / "spam_classifier.joblib").write_text("corrupted")
    (tmp_path / "threshold.joblib").write_text("corrupted")

    with pytest.raises(RuntimeError, match="Model loading failed"):
        load_model()
