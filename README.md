# 🛡️ SpamShield – AI-Powered SMS Spam Detector

SpamShield is a machine learning application that classifies SMS messages as **Spam** or **Ham (Legitimate)** using Natural Language Processing (NLP) and a Linear Support Vector Machine (Linear SVM).

The application provides an interactive interface built with Streamlit, allowing users to enter SMS messages and receive instant predictions.

## ✨ Features

- SMS spam and legitimate message classification.
- TF-IDF text feature extraction.
- Linear SVM classification model.
- Configurable decision threshold.
- Input validation and error handling.
- Interactive Streamlit interface.
- Automated unit and integration tests.
- Responsive user interface.

## 🧠 Machine Learning Workflow

1. Data collection and exploration.
2. Data cleaning and duplicate removal.
3. Stratified train-test splitting.
4. Text vectorization using TF-IDF.
5. Model training and comparison.
6. Cross-validation and model evaluation.
7. Decision threshold selection.
8. Model serialization using Joblib.
9. Integration with the Streamlit application.

### Model Selection

Three classification algorithms were evaluated:

- Multinomial Naive Bayes
- Logistic Regression
- Linear Support Vector Machine (Linear SVM)

Linear SVM was selected based on its overall classification performance.

### Model Performance

The selected model's default-threshold and threshold of -0.20 held-out test results were:

| Metric         | threshold(0) | threshold(-0.20) |
| -------------- | -----------: | ---------------: |
| Accuracy       |    98.16%    |      98.26%      |
| Spam Precision |    96.67%    |      94.44%      | 
| Spam Recall    |    88.55%    |      90.84%      |
| Spam F1-score  |    92.43%    |      92.61%      |

**Evaluation note:** The held-out test set was also examined during threshold experimentation. These figures should therefore be treated as exploratory results rather than an independent final benchmark.

## 🛠️ Tech Stack

| Technology           | Purpose              |
| -------------------- | -------------------- |
| Python               | Programming language |
| Scikit-learn         | Machine learning     |
| Pandas               | Data manipulation    |
| NumPy                | Numerical operations |
| Matplotlib & Seaborn | Data visualization   |
| Streamlit            | Web application      |
| Joblib               | Model serialization  |
| Pytest               | Automated testing    |
| Git & GitHub         | Version control      |

## 📁 Project Structure

```text
SpamShield/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── 02_model_training_evaluation.ipynb
│
├── models/
│   ├── spam_classifier.joblib
│   └── threshold.joblib
│
├── src/
│   ├── __init__.py
│   ├── model_loader.py
│   └── predict.py
│
├── tests/
│   ├── test_integration.py
│   ├── test_model_loader.py
│   └── test_predict.py
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vinay070602-lab/SpamShield
cd SpamShield
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 🧪 Running Tests

Run the complete automated test suite:

```bash
python -m pytest -v
```

The project includes unit tests, integration tests, input validation tests, and model-loading error-handling tests.

## 📊 Dataset

SpamShield uses the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository.

- Original dataset: 5,572 SMS messages.
- Cleaned dataset: 5,169 messages after removing exact duplicate rows.
- Ham messages: 4,516.
- Spam messages: 653.

Dataset source:

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## ⚠️ Disclaimer

SpamShield is an educational machine learning project. Its predictions are not guaranteed to be correct. Users should exercise caution when interacting with suspicious messages, links, or requests for personal information.

## 👨‍💻 Author

**Vinay**

AI/ML Engineering Enthusiast

---

*Built as an end-to-end machine learning project to explore NLP, model evaluation, software engineering, and application deployment.*
