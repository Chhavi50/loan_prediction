import streamlit as st
import pickle
import numpy as np

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="💰",
    layout="wide"
)

# ================= THEME CSS =================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=DM+Sans:wght@400;500&display=swap');

/* ---- Base ---- */
*, *::before, *::after { box-sizing: border-box; }

.stApp {
    background: #f0f4ff;
    font-family: 'DM Sans', sans-serif;
    color: #0f172a;
}

.main .block-container {
    padding-top: 2rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
    max-width: 900px;
}

/* ---- Sidebar (LEFT) ---- */
section[data-testid="stSidebar"] {
    left: 0;
    right: auto;
    background: linear-gradient(160deg, #1e3a5f 0%, #0f2040 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] > div {
    width: 340px;
    padding: 2rem 2rem 2rem 2rem;
}

/* Inner content wrapper — center everything with consistent margins */
section[data-testid="stSidebar"] .block-container,
[data-testid="stSidebar"] > div > div {
    padding-left: 0.5rem !important;
    padding-right: 0.5rem !important;
}

/* Ensure all sidebar widgets stretch full width */
[data-testid="stSidebar"] .stSelectbox,
[data-testid="stSidebar"] .stNumberInput {
    width: 100% !important;
    margin-bottom: 4px;
}

[data-testid="stSidebar"] .stSelectbox > div,
[data-testid="stSidebar"] .stNumberInput > div {
    width: 100% !important;
}

/* Section headers inside sidebar */
[data-testid="stSidebar"] .stMarkdown p strong {
    font-family: 'Sora', sans-serif !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    color: #7eb3e8 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

[data-testid="stSidebar"] * {
    color: #e2eaf7 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] label {
    font-size: 13px !important;
    font-weight: 500 !important;
    color: #94b4d8 !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* Sidebar input fields */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    background-color: rgba(255,255,255,0.07) !important;
    color: #ffffff !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 8px !important;
}

/* Sidebar selectbox */
[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] span {
    color: #ffffff !important;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.1) !important;
    margin: 1.2rem 0 !important;
}

/* ---- Heading ---- */
h1 {
    font-family: 'Sora', sans-serif !important;
    font-size: 42px !important;
    font-weight: 800 !important;
    color: #1e3a5f !important;
    line-height: 1.2 !important;
    margin-bottom: 6px !important;
}

h2 {
    font-family: 'Sora', sans-serif !important;
    font-weight: 700 !important;
    color: #1e3a5f !important;
}

/* ---- Info Cards ---- */
.info-card {
    background: #ffffff;
    border-radius: 16px;
    padding: 28px 32px;
    border: 1px solid #dbe4f5;
    box-shadow: 0 2px 16px rgba(30,58,95,0.07);
    margin-bottom: 24px;
}

.info-card p {
    font-size: 16px;
    color: #4a5d7a;
    margin: 0;
    line-height: 1.7;
}

.info-card .icon-row {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 12px;
}

.info-card .icon-row span {
    font-size: 28px;
}

/* ---- Step badges ---- */
.steps-row {
    display: flex;
    gap: 12px;
    margin: 24px 0;
    flex-wrap: wrap;
}

.step-badge {
    background: #e8f0fe;
    color: #1e3a5f;
    border-radius: 100px;
    padding: 8px 18px;
    font-size: 13px;
    font-weight: 600;
    display: flex;
    align-items: center;
    gap: 6px;
}

.step-badge .num {
    background: #1e3a5f;
    color: white;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    font-weight: 700;
}

/* ---- Result Card ---- */
.result-approved {
    background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
    border: 1.5px solid #34d399;
    border-radius: 16px;
    padding: 32px;
    text-align: center;
    margin-top: 20px;
}

.result-approved .result-title {
    font-family: 'Sora', sans-serif;
    font-size: 26px;
    font-weight: 800;
    color: #064e3b;
    margin-bottom: 8px;
}

.result-approved .result-sub {
    font-size: 15px;
    color: #065f46;
}

.result-rejected {
    background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
    border: 1.5px solid #f87171;
    border-radius: 16px;
    padding: 32px;
    text-align: center;
    margin-top: 20px;
}

.result-rejected .result-title {
    font-family: 'Sora', sans-serif;
    font-size: 26px;
    font-weight: 800;
    color: #7f1d1d;
    margin-bottom: 8px;
}

.result-rejected .result-sub {
    font-size: 15px;
    color: #991b1b;
}

/* Probability bar container */
.prob-wrap {
    margin-top: 20px;
    background: white;
    border-radius: 12px;
    padding: 20px 24px;
    border: 1px solid #dbe4f5;
}

.prob-label {
    font-size: 13px;
    font-weight: 600;
    color: #4a5d7a;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 10px;
}

.prob-bar-bg {
    background: #e8f0fe;
    border-radius: 100px;
    height: 14px;
    overflow: hidden;
    margin-bottom: 8px;
}

.prob-bar-fill-green {
    height: 100%;
    border-radius: 100px;
    background: linear-gradient(90deg, #34d399, #059669);
    transition: width 0.8s ease;
}

.prob-bar-fill-red {
    height: 100%;
    border-radius: 100px;
    background: linear-gradient(90deg, #f87171, #dc2626);
    transition: width 0.8s ease;
}

.prob-value {
    font-family: 'Sora', sans-serif;
    font-size: 28px;
    font-weight: 800;
    color: #1e3a5f;
}

/* ---- Predict Button ---- */
.stButton > button {
    background: linear-gradient(90deg, #1e3a5f, #2563eb) !important;
    color: white !important;
    border-radius: 12px !important;
    height: 3.2em !important;
    width: 100% !important;
    font-size: 16px !important;
    border: none !important;
    font-weight: 700 !important;
    font-family: 'Sora', sans-serif !important;
    letter-spacing: 0.03em;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 14px rgba(37,99,235,0.35) !important;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #1e3a5f) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(37,99,235,0.45) !important;
}

/* ---- Divider ---- */
hr {
    border-color: #dbe4f5 !important;
    margin: 24px 0 !important;
}

/* ---- Caption / Footer ---- */
.stCaption, footer {
    color: #94a3b8 !important;
    font-size: 13px !important;
}

/* ---- Number input ---- */
input[type="number"] {
    background-color: #f8faff !important;
    color: #1e3a5f !important;
    border: 1.5px solid #c7d7f5 !important;
    border-radius: 8px !important;
}

/* ---- Selectbox (main area) ---- */
div[data-baseweb="select"] > div {
    background-color: #f8faff !important;
    border: 1.5px solid #c7d7f5 !important;
    border-radius: 8px !important;
    color: #1e3a5f !important;
}

</style>
""", unsafe_allow_html=True)

# ================= LOAD MODEL =================

model = pickle.load(open("loan_model.pkl", "rb"))

# ================= SIDEBAR (LEFT) =================

st.sidebar.markdown("## 📋 Applicant Details")
st.sidebar.markdown("---")

st.sidebar.markdown("**Personal Info**")
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
married = st.sidebar.selectbox("Marital Status", ["Yes", "No"])
dependents = st.sidebar.selectbox("Number of Dependents", [0, 1, 2, 3])
education = st.sidebar.selectbox("Education Level", ["Graduate", "Not Graduate"])
self_employed = st.sidebar.selectbox("Self Employed", ["Yes", "No"])

st.sidebar.markdown("---")
st.sidebar.markdown("**Financial Info**")

applicant_income = st.sidebar.number_input("Applicant Income (₹)", min_value=0, step=1000)
coapplicant_income = st.sidebar.number_input("Co-applicant Income (₹)", min_value=0, step=1000)
loan_amount = st.sidebar.number_input("Loan Amount (₹ thousands)", min_value=0, step=10)
loan_term = st.sidebar.number_input("Loan Term (months)", min_value=0, step=12, value=360)
credit_history = st.sidebar.selectbox("Credit History", [1, 0], format_func=lambda x: "Good (1)" if x == 1 else "Poor (0)")
property_area = st.sidebar.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

# ================= ENCODING =================

gender_enc = 1 if gender == "Male" else 0
married_enc = 1 if married == "Yes" else 0
education_enc = 0 if education == "Graduate" else 1
self_employed_enc = 1 if self_employed == "Yes" else 0
property_area_enc = {"Urban": 2, "Semiurban": 1, "Rural": 0}[property_area]

# ================= MAIN CONTENT (RIGHT) =================

st.markdown("<h1>💰 Loan Approval<br>Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='font-size:17px; color:#4a5d7a; margin-bottom:28px;'>ML-powered instant eligibility check for loan applications</p>", unsafe_allow_html=True)

st.markdown("""
<div class='info-card'>
    <div class='icon-row'><span>🤖</span><strong style='font-family:Sora,sans-serif; font-size:18px; color:#1e3a5f;'>How it works</strong></div>
    <p>Fill in the applicant's personal and financial details in the <strong>left sidebar</strong>, then click <strong>Predict</strong> below. Our trained model will instantly evaluate the application.</p>
</div>

<div class='steps-row'>
    <div class='step-badge'><span class='num'>1</span> Enter Details</div>
    <div class='step-badge'><span class='num'>2</span> Click Predict</div>
    <div class='step-badge'><span class='num'>3</span> View Result</div>
</div>
""", unsafe_allow_html=True)

predict_clicked = st.button("🔍  Predict Loan Status")

# ================= PREDICTION =================

if predict_clicked:

    features = np.array([[
        gender_enc,
        married_enc,
        dependents,
        education_enc,
        self_employed_enc,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_term,
        credit_history,
        property_area_enc
    ]])

    prediction = model.predict(features)
    prediction_proba = model.predict_proba(features)
    approval_prob = round(prediction_proba[0][1] * 100, 1)

    if prediction[0] == 1:
        st.markdown(f"""
        <div class='result-approved'>
            <div style='font-size:48px; margin-bottom:8px;'>✅</div>
            <div class='result-title'>Loan Approved</div>
            <div class='result-sub'>This application meets the eligibility criteria.</div>
        </div>
        <div class='prob-wrap'>
            <div class='prob-label'>Approval Probability</div>
            <div class='prob-bar-bg'>
                <div class='prob-bar-fill-green' style='width:{approval_prob}%'></div>
            </div>
            <div class='prob-value'>{approval_prob}%</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class='result-rejected'>
            <div style='font-size:48px; margin-bottom:8px;'>❌</div>
            <div class='result-title'>Loan Rejected</div>
            <div class='result-sub'>This application does not meet the eligibility criteria.</div>
        </div>
        <div class='prob-wrap'>
            <div class='prob-label'>Approval Probability</div>
            <div class='prob-bar-bg'>
                <div class='prob-bar-fill-red' style='width:{approval_prob}%'></div>
            </div>
            <div class='prob-value'>{approval_prob}%</div>
        </div>
        """, unsafe_allow_html=True)

# ================= FOOTER =================

st.markdown("---")
st.caption("Built with Streamlit & Machine Learning · Loan Approval Prediction System")