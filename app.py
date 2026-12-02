# Imports Libraries and frameworks
import streamlit as st
import config

from src.model_loader import load_model
from src.predict import predict_message


st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon="🛡️",
    layout="centered"
)

st.markdown(
    """
    <style>

    /* Main application background */
    .stApp {
        background-color: black;
        
    }

    /* Main content width and spacing */
    .block-container {
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Main heading */
    h1 {
        color: #172554;
        font-weight: 800;
    }

    /* Section headings */
    h2, h3 {
        color: #1e293b;
    }

    /* Primary button */
    .stButton > button {
        background-color: #4f46e5;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #3730a3;
        color: white;
        border: none;
    }

    /* Text area */
    .stTextArea textarea {
        border-radius: 10px;
        border: 1px solid #cbd5e1;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background-color: gray;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    </style>
    """,
    unsafe_allow_html=True
)
#------------------Load the model----------------
@st.cache_resource
def get_model():
    return load_model()


model, threshold = get_model()

#-------------Header Part----------------

st.title("🛡️ SpamShield")

st.markdown(
    "### AI-Powered SMS Spam Detection"
)

st.caption(
    "Intelligent message classification using Natural Language Processing and Machine Learning."
)

st.divider()

#---------------Main part--------

st.write(
    "SpamShield is an AI-powered SMS detection tool that uses "
    "Natural Language Processing and Machine Learning to identify "
    "potentially unwanted messages. Enter an SMS and let our trained "
    "model classify it as Spam or Ham, helping you recognize "
    "suspicious messages before interacting with them."
)

st.divider()

st.subheader("🔍 Analyze Your Message")

st.write(
    "Enter an SMS message below. SpamShield will analyze "
    "its content and classify it as Spam or Ham."
)

message = st.text_area(
    "Your SMS Message",
    height=180,
    max_chars=config.MAX_MESSAGE_LENGTH,
    placeholder="Example: Congratulations! You have won a free prize..."
)

st.caption(f"Characters: {len(message)} / 2000")

cleaned_message = message.strip()

if st.button("Check Message", type="primary"):

    if not cleaned_message:
        st.warning("Please enter a message first!")

    else:
        try:
            prediction, score = predict_message(
                cleaned_message,
                model,
                threshold
            )

            with st.container(border=True):

                st.subheader("Analysis Result")

                if prediction == "spam":
                    st.error("🚨 Spam Detected!")
                    st.write(
                        "This message has been classified as potentially unwanted spam."
                    )

                    st.caption(
                        "Recommendation: Avoid clicking suspicious links "
                        "or sharing personal information."
                    )

                else:
                    st.success("✅ Likely a Normal Message (Ham)")
                    st.write(
                        "Our model classified this message as ham."
                    )

                    st.caption(
                        "Remember: A HAM prediction does not guarantee "
                        "that a message is safe."
                    )

        except ValueError as error:
            st.warning(str(error))
            

st.divider()

st.subheader("📊 About SpamShield")

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.metric("ML Algorithm", "Linear SVM")

with col2:
    st.metric("Text Processing", "TF-IDF")

with col3:
    st.metric("Task", "Binary Classification")

st.divider()

st.info(
    "⚠️ Disclaimer: SpamShield uses a machine-learning model to classify messages. Predictions may be incorrect. Always exercise caution before clicking links or sharing personal information."
)

st.divider()

st.caption(
    "© 2026 SpamShield | Built with Python, Streamlit and Scikit-learn."
)

st.caption(
    "An educational Machine Learning project. "
    "Predictions are not guaranteed to be accurate."
)
