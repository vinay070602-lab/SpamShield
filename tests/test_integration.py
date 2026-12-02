from src.model_loader import load_model
from src.predict import predict_message


def test_real_model_spam_prediction():

    model, threshold = load_model()

    message = (
        "Congratulations! You have won a free iPhone. "
        "Click here to claim your prize."
    )

    prediction, score = predict_message(
        message,
        model,
        threshold
    )

    assert prediction == "spam"
    assert isinstance(score, float)


def test_real_model_ham_prediction():

    model, threshold = load_model()

    message = "Hey, are we still meeting for lunch tomorrow?"

    prediction, score = predict_message(
        message,
        model,
        threshold
    )

    assert prediction == "ham"
    assert isinstance(score, float)