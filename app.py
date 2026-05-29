import streamlit as st
import joblib
import numpy as np

model = joblib.load('loan_model.pkl')
scaler = joblib.load('scaler.pkl')

st.set_page_config(page_title="Loan Default Predictor", page_icon="🏦", layout="centered")

st.markdown("""
    <style>
    .main { padding: 2rem; }
    .stButton>button { width: 100%; padding: 0.75rem; font-size: 16px; }
    </style>
""", unsafe_allow_html=True)

st.markdown("# 🏦 Loan Default Predictor")
st.markdown("Fill in the applicant details below to get an instant prediction.")
st.divider()

st.markdown("#### 👤 Personal Details")
col1, col2 = st.columns(2)
with col1:
    
    dependents = st.selectbox('Dependents', ['0', '1', '2', '3+'])
    self_employed = st.selectbox('Self Employed', ['No', 'Yes'])
with col2:
    married = st.selectbox('Married', ['Yes', 'No'])
    education = st.selectbox('Education', ['Graduate', 'Not Graduate'])
    property_area = st.selectbox('Property Area', ['Urban', 'Semiurban', 'Rural'])

st.divider()
st.markdown("#### 💰 Financial Details")
col3, col4 = st.columns(2)
with col3:
    applicant_income = st.number_input('Applicant Income (₹)', min_value=0)
    loan_amount = st.number_input('Loan Amount (in thousands)', min_value=0)
    credit_history = st.selectbox('Credit History', [1.0, 0.0], format_func=lambda x: 'Good (1.0)' if x == 1.0 else 'Bad (0.0)')
with col4:
    coapplicant_income = st.number_input('Coapplicant Income (₹)', min_value=0)
    loan_term = st.selectbox('Loan Term (months)', [360, 120, 180, 240, 300, 480])

st.divider()

if st.button('🔍 Predict Loan Eligibility'):
    
    married = 1 if married == 'Yes' else 0
    dependents = 3 if dependents == '3+' else int(dependents)
    education = 0 if education == 'Graduate' else 1
    self_employed = 1 if self_employed == 'Yes' else 0
    property_area = 2 if property_area == 'Urban' else (1 if property_area == 'Semiurban' else 0)

    input_data = np.array([[ married, dependents, education, self_employed,
                            applicant_income, coapplicant_income, loan_amount,
                            loan_term, credit_history, property_area]])

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]

    if prediction == 1:
        st.success(f'✅ Loan Approved! Confidence: {probability:.0%}')
        st.progress(float(probability))
        st.info("💡 The applicant meets eligibility criteria based on their profile.")
    else:
        st.error(f'❌ Loan Rejected! Confidence: {1-probability:.0%}')
        st.progress(float(1-probability))
        st.warning("💡 The applicant does not meet eligibility criteria based on their profile.")

st.divider()
st.caption("💡 Tip: Credit history is the strongest predictor of loan approval.")