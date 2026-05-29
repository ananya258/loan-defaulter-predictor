# 🏦 Loan Default Predictor

A machine learning web app that predicts whether a loan applicant will default or get approved, built using Logistic Regression and deployed with Streamlit.

## 🚀 Live Demo
[Try the app here](https://huggingface.co/spaces/ananya0/loan-default-predictor)

## 📌 Problem Statement
Banks need to assess loan applicants and predict the risk of default. This app takes applicant details as input and predicts loan approval probability instantly.

## 🛠️ Tech Stack
- Python
- Scikit-learn (Logistic Regression)
- Pandas, NumPy
- Streamlit
- Deployed on HuggingFace Spaces

## 📊 Model Performance
- Accuracy: 79%
- ROC-AUC: evaluated on 20% holdout test set
- Key insight: Credit history is the strongest predictor of loan approval

## ⚖️ Responsible AI Note
Gender was intentionally excluded from the model to prevent discriminatory predictions , a common requirement in ethical fintech ML systems.

## 🔍 Features Used
- Marital status, Dependents, Education
- Self employment status, Property area
- Applicant & coapplicant income
- Loan amount, Loan term
- Credit history

## 📈 Future Improvements
- Upgrade to Random Forest / XGBoost for better rejection accuracy (currently 42% recall for rejections)
- Add SHAP values to explain individual predictions
- Handle class imbalance with SMOTE

## 👩‍💻 Author
Ananya — BTech CSE, KIIT University
