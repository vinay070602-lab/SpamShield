
import config


def predict_message(message, model, threshold):

    if not isinstance(message, str):
        raise ValueError("Message must be a string.")

    cleaned_message = message.strip()

    if not cleaned_message:
        raise ValueError("Message cannot be empty.")

    if len(cleaned_message) > config.MAX_MESSAGE_LENGTH:
        raise ValueError(
            f"Message cannot exceed {config.MAX_MESSAGE_LENGTH} characters."
        )

    score = model.decision_function([cleaned_message])[0]

    if score > threshold:
        prediction = "spam"
    else:
        prediction = "ham"

    return prediction, score
