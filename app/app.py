"""
Employee Attrition Risk Predictor (Streamlit app)
Run from the project folder:   streamlit run app/app.py
"""
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
bundle = joblib.load(ROOT / "models" / "attrition_model.joblib")
pipe, threshold = bundle["pipeline"], bundle["threshold"]
cat_features, num_features = bundle["cat_features"], bundle["num_features"]
data = pd.read_csv(ROOT / "data" / "processed" / "employees_clean.csv")

st.set_page_config(page_title="Attrition Risk Predictor", page_icon="📉", layout="centered")
st.title("Employee Attrition Risk Predictor")
st.caption(f"Model: {bundle['model_name']}  |  An employee is flagged as High risk when the score is at least {threshold:.2f}")

SAT = {1: "1 - Low", 2: "2 - Medium", 3: "3 - High", 4: "4 - Very High"}
WLB = {1: "1 - Bad", 2: "2 - Good", 3: "3 - Better", 4: "4 - Best"}

with st.form("employee"):
    c1, c2 = st.columns(2)
    with c1:
        age = st.slider("Age", 18, 60, 30)
        department = st.selectbox("Department", sorted(data["Department"].unique()))
        roles = sorted(data.loc[data["Department"] == department, "JobRole"].unique())
        job_role = st.selectbox("Job role", roles)
        job_level = st.selectbox("Job level (1 junior - 5 senior)", [1, 2, 3, 4, 5])
        income = st.number_input("Monthly income", 1000, 20000, 5000, step=500)
        overtime = st.radio("Works overtime?", ["No", "Yes"], horizontal=True)
        marital = st.selectbox("Marital status", ["Single", "Married", "Divorced"])
        travel = st.selectbox("Business travel", ["Non-Travel", "Travel_Rarely", "Travel_Frequently"])
    with c2:
        total_years = st.slider("Total working years", 0, 40, 8)
        years_company = st.slider("Years at this company", 0, 40, min(5, total_years))
        years_promo = st.slider("Years since last promotion", 0, 15, 1)
        num_companies = st.slider("Number of companies worked at before", 0, 9, 2)
        distance = st.slider("Distance from home (km)", 1, 29, 7)
        job_sat = st.select_slider("Job satisfaction", options=[1, 2, 3, 4], value=3, format_func=SAT.get)
        env_sat = st.select_slider("Environment satisfaction", options=[1, 2, 3, 4], value=3, format_func=SAT.get)
        wlb = st.select_slider("Work-life balance", options=[1, 2, 3, 4], value=3, format_func=WLB.get)
    submitted = st.form_submit_button("Predict attrition risk", use_container_width=True)

if submitted:
    # Start from a "typical" employee (median / most common values), then overwrite with the form inputs
    row = {c: data[c].median() for c in num_features}
    row.update({c: data[c].mode()[0] for c in cat_features})
    row.update({
        "Age": age, "Department": department, "JobRole": job_role, "JobLevel": job_level,
        "MonthlyIncome": income, "OverTime": overtime, "MaritalStatus": marital, "BusinessTravel": travel,
        "TotalWorkingYears": total_years, "YearsAtCompany": min(years_company, total_years),
        "YearsSinceLastPromotion": min(years_promo, years_company), "NumCompaniesWorked": num_companies,
        "DistanceFromHome": distance, "JobSatisfaction": job_sat, "EnvironmentSatisfaction": env_sat,
        "WorkLifeBalance": wlb,
    })
    row["YearsInCurrentRole"] = min(row["YearsInCurrentRole"], row["YearsAtCompany"])
    row["YearsWithCurrManager"] = min(row["YearsWithCurrManager"], row["YearsAtCompany"])
    # Engineered features (same formulas as notebook 1)
    row["TenureRatio"] = row["YearsAtCompany"] / (row["TotalWorkingYears"] + 1)
    row["YearsWithoutPromotionRatio"] = row["YearsSinceLastPromotion"] / (row["YearsAtCompany"] + 1)
    row["TotalSatisfaction"] = (row["JobSatisfaction"] + row["EnvironmentSatisfaction"]
                                + row["RelationshipSatisfaction"] + row["WorkLifeBalance"])

    X = pd.DataFrame([row])[cat_features + num_features]
    score = float(pipe.predict_proba(X)[0, 1])
    level = "High" if score >= threshold else ("Medium" if score >= 0.30 else "Low")
    colour = {"High": "#C0392B", "Medium": "#E67E22", "Low": "#27AE60"}[level]

    st.markdown(f"<h2 style='color:{colour}'>{level} risk: {score * 100:.1f}%</h2>", unsafe_allow_html=True)
    st.progress(score)

    # Explain: which inputs push this employee's risk up the most
    model = pipe.named_steps["model"]
    if hasattr(model, "coef_"):
        z = pipe.named_steps["prep"].transform(X)
        z = z.toarray()[0] if hasattr(z, "toarray") else z[0]
        names = [n.replace("num__", "").replace("cat__", "") for n in pipe.named_steps["prep"].get_feature_names_out()]
        contrib = pd.Series(z * model.coef_[0], index=names).sort_values(ascending=False)
        up = contrib[contrib > 0].head(5)
        if len(up):
            st.subheader("Main factors increasing risk")
            zs = pd.Series(z, index=names)
            for name, val in up.items():
                # numeric feature: say whether this employee's value is high or low vs the company average
                label = (("High " if zs[name] > 0 else "Low ") + name) if name in num_features else name.replace("_", ": ", 1)
                st.write(f"- **{label}** (+{val:.2f})")
    st.caption("The score is a relative risk score used to rank employees, not an exact probability.")
