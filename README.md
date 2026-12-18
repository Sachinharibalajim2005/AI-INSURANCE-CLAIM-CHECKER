# AI Insurance Claim Checker

A Streamlit prototype for entering medical insurance claim details and performing basic consistency/document checklist checks.

## Features
- Patient, policy, diagnosis, treatment, hospital, and expense fields
- Medical document checklist
- Basic rule-based checks for claim amount, policy limit, dates, and missing details
- Claim summary and CSV download

## Setup (Windows)
1. Install Python 3.10+.
2. Open PowerShell in this folder.
3. Create and activate a virtual environment (optional but recommended):

```powershell
python -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```powershell
pip install -r requirements.txt
```

5. Run the app:

```powershell
streamlit run app.py
```

## GitHub push
```powershell
git init
git add .
git commit -m "Initial commit - AI Insurance Claim Checker"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AI-Insurance-Claim-Checker.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use your own repository URL.

## Important
This is a demo prototype, not an insurer's official decision system. It does not verify policy documents or detect fraud using a trained AI model. Use fictional sample data only; do not upload real patient records or sensitive medical information to a public repository.
