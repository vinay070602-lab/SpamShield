import pytest

from src.predict import predict_message

class FakeModel:

    def __init__(self, score):
        self.score = score
        self.received_messages = None

    def decision_function(self, messages):
        self.received_messages = messages
        return [self.score]

#Test 1 – Spam prediction

def test_spam_prediction():

    model = FakeModel(0.5)
    threshold = -0.20

    prediction, score = predict_message(
        "Congratulations! You won a prize.",
        model,
        threshold
    )

    assert prediction == "spam"
    assert score == 0.5

#Test 2 – Ham prediction

def test_ham_prediction():

    model = FakeModel(-0.5)
    threshold = -0.20

    prediction, score = predict_message(
        "Hello, how are you?",
        model,
        threshold
    )

    assert prediction == "ham"
    assert score == -0.5

#Test 3 – Empty message

def test_empty_message():

    model = FakeModel(0.5)

    with pytest.raises(ValueError):
        predict_message(
            "",
            model,
            -0.20
        )

#Test 4 Whitespace-only message

def test_whitespace_message():

    model = FakeModel(0.5)

    with pytest.raises(ValueError):
        predict_message(
            "     ",
            model,
            -0.20
        )

#Test 5 – Threshold boundary

def test_threshold_boundary():

    model = FakeModel(-0.20)
    threshold = -0.20

    prediction, score = predict_message(
        "A test message",
        model,
        threshold
    )

    assert prediction == "ham"

#Test 6 – Whitespace trimming

def test_message_whitespace_trimming():

    model = FakeModel(0.5)

    predict_message(
        "   Hello there!   ",
        model,
        -0.20
    )

    assert model.received_messages == ["Hello there!"]

# three more tests


def test_invalid_input_type():
    model = FakeModel(0.5)

    with pytest.raises(ValueError, match="Message must be a string"):
        predict_message(123, model, -0.20)


def test_none_input():
    model = FakeModel(0.5)

    with pytest.raises(ValueError, match="Message must be a string"):
        predict_message(None, model, -0.20)


def test_message_exceeds_max_length():
    model = FakeModel(0.5)
    message = "A" * 2001

    with pytest.raises(ValueError, match="cannot exceed"):
        predict_message(message, model, -0.20)
