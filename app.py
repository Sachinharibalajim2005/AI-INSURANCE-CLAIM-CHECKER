import streamlit as st
from datetime import date
import pandas as pd

st.set_page_config(page_title="AI Insurance Claim Checker", page_icon="🏥", layout="wide")
st.title("🏥 AI Insurance Claim Checker")
st.subheader("AI-Powered Insurance Claim Analysis System")
st.caption("Demo prototype — use fictional data only. This tool does not make real insurance decisions.")

with st.form("claim_form"):
    st.header("📋 Enter Claim Details")
    c1, c2 = st.columns(2)
    with c1:
        patient_name = st.text_input("Patient Name", "Sample Patient")
        age = st.number_input("Age", min_value=0, max_value=120, value=45)
        policy_number = st.text_input("Policy Number", "DEMO-INS-001")
        insurer = st.text_input("Insurance Company", "Sample Health Insurance")
        diagnosis = st.text_input("Medical Diagnosis", "Acute Appendicitis")
        treatment = st.text_area("Treatment Details", "Laparoscopic appendectomy, postoperative monitoring, antibiotics, and follow-up advice.")
    with c2:
        hospital = st.text_input("Hospital Name", "Sample Hospital")
        admission = st.date_input("Admission Date", value=date.today())
        discharge = st.date_input("Discharge Date", value=date.today())
        policy_limit = st.number_input("Policy Coverage Limit (₹)", min_value=0, value=500000, step=10000)
        bill_amount = st.number_input("Total Medical Bill (₹)", min_value=0, value=185000, step=1000)
        claim_amount = st.number_input("Claim Amount (₹)", min_value=0, value=175000, step=1000)
    st.header("📎 Document Checklist")
    d1, d2, d3, d4 = st.columns(4)
    bills = d1.checkbox("Medical Bills", True)
    discharge_summary = d2.checkbox("Discharge Summary", True)
    prescription = d3.checkbox("Prescription", True)
    reports = d4.checkbox("Diagnostic Reports", True)
    submitted = st.form_submit_button("🔍 Analyze Claim", type="primary")

if submitted:
    st.header("📊 Claim Analysis Summary")
    missing = []
    if not bills: missing.append("Medical Bills")
    if not discharge_summary: missing.append("Discharge Summary")
    if not prescription: missing.append("Prescription")
    if not reports: missing.append("Diagnostic Reports")
    issues = []
    if claim_amount > bill_amount:
        issues.append("Claim amount is greater than the entered medical bill.")
    if claim_amount > policy_limit:
        issues.append("Claim amount exceeds the entered policy coverage limit.")
    if discharge < admission:
        issues.append("Discharge date is earlier than admission date.")
    if not diagnosis.strip():
        issues.append("Medical diagnosis is missing.")
    if not treatment.strip():
        issues.append("Treatment details are missing.")

    if missing or issues:
        status = "Under Review"
    else:
        status = "Demo: No basic input issues detected"

    a, b, c = st.columns(3)
    a.metric("Review Status", status)
    b.metric("Claim Amount", f"₹{claim_amount:,.0f}")
    c.metric("Documents Missing", len(missing))

    if missing:
        st.warning("Missing documents: " + ", ".join(missing))
    if issues:
        st.error("Input checks flagged: " + " | ".join(issues))
    if not missing and not issues:
        st.success("All listed documents are checked and no basic data inconsistency was detected.")

    st.info("This is a rule-based demo summary, not a real AI fraud detection model or insurer approval. Actual eligibility requires policy terms and professional claim review.")
    summary = {
        "Patient": patient_name, "Age": age, "Policy Number": policy_number,
        "Insurer": insurer, "Diagnosis": diagnosis, "Treatment": treatment,
        "Hospital": hospital, "Admission": str(admission), "Discharge": str(discharge),
        "Policy Limit (₹)": policy_limit, "Bill Amount (₹)": bill_amount,
        "Claim Amount (₹)": claim_amount, "Review Status": status,
        "Missing Documents": ", ".join(missing), "Input Flags": "; ".join(issues)
    }
    st.download_button("⬇️ Download Claim Summary (CSV)", pd.DataFrame([summary]).to_csv(index=False), "claim_summary.csv", "text/csv")
