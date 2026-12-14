"""
Employee Attrition Risk Predictor (Streamlit app)
Run from the project folder:   streamlit run app/app.py
"""
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
bundle = joblib.load(ROOT / "models" / "attrition_model.joblib")
pipe, threshold = bundle["pipeline"], bundle["threshold"]
cat_features, num_features = bundle["cat_features"], bundle["num_features"]
data = pd.read_csv(ROOT / "data" / "processed" / "employees_clean.csv")

st.set_page_config(page_title="Attrition Risk Predictor", page_icon="📉", layout="centered")

# ---------------------------------------------------------------- styling
# Same palette as the Power BI dashboard: indigo #4F46E5, pink #F43F5E, teal #14B8A6, amber #F59E0B
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #EEF2FF 0%, #F8FAFC 55%); }
.block-container { padding-top: 3.5rem; max-width: 860px; }
.hero { background: linear-gradient(120deg, #4F46E5 0%, #7C3AED 50%, #F43F5E 100%);
        border-radius: 20px; padding: 28px 30px; color: white; box-shadow: 0 10px 30px rgba(79,70,229,.25); }
.hero h1 { color: white; font-size: 2.1rem; margin: 0 0 6px 0; padding: 0; }
.hero p { color: #E0E7FF; margin: 0; font-size: 1rem; }
.kpis { display: flex; gap: 12px; margin: 18px 0 6px; flex-wrap: wrap; }
.kpi { flex: 1; min-width: 150px; background: white; border-radius: 14px; padding: 14px 16px;
       box-shadow: 0 4px 14px rgba(15,23,42,.06); border-top: 4px solid #4F46E5; }
.kpi .v { font-size: 1.5rem; font-weight: 700; color: #1E293B; }
.kpi .l { font-size: .8rem; color: #64748B; text-transform: uppercase; letter-spacing: .04em; }
.kpi.pink { border-top-color: #F43F5E; } .kpi.teal { border-top-color: #14B8A6; } .kpi.amber { border-top-color: #F59E0B; }
.section { font-weight: 700; color: #4F46E5; font-size: 1.02rem; margin: 6px 0 2px; }
[data-testid="stVerticalBlockBorderWrapper"] { background: white; border: none; border-radius: 18px; padding: 22px 24px;
                         box-shadow: 0 6px 22px rgba(15,23,42,.07); }
.stButton button {
    background: linear-gradient(90deg, #4F46E5, #F43F5E) !important; color: white !important; border: none !important;
    border-radius: 12px !important; font-weight: 700 !important; font-size: 1.05rem !important; padding: .7rem 0 !important; }
.result { border-radius: 18px; padding: 24px 26px; color: white; margin-top: 18px;
          box-shadow: 0 10px 28px rgba(15,23,42,.15); }
.result.High { background: linear-gradient(120deg, #F43F5E, #E11D48); }
.result.Medium { background: linear-gradient(120deg, #F59E0B, #EA580C); }
.result.Low { background: linear-gradient(120deg, #14B8A6, #0D9488); }
.result .lvl { font-size: .9rem; text-transform: uppercase; letter-spacing: .12em; opacity: .9; }
.result .pct { font-size: 3.2rem; font-weight: 800; line-height: 1.1; }
.result .msg { font-size: 1rem; opacity: .95; }
.gauge { position: relative; height: 14px; border-radius: 8px; margin: 18px 0 6px;
         background: linear-gradient(90deg, #14B8A6 0%, #14B8A6 27%, #F59E0B 33%, #F59E0B 54%, #F43F5E 62%, #F43F5E 100%); }
.gauge .mark { position: absolute; top: -6px; width: 6px; height: 26px; background: #1E293B; border-radius: 3px; }
.gauge-l { position: relative; height: 18px; font-size: .78rem; color: #64748B; }
.gauge-l span { position: absolute; transform: translateX(-50%); }
.card { background: white; border-radius: 16px; padding: 18px 20px; margin-top: 16px;
        box-shadow: 0 6px 22px rgba(15,23,42,.07); }
.card h4 { margin: 0 0 10px 0; color: #1E293B; }
.fac { display: flex; align-items: center; gap: 10px; margin: 8px 0; }
.fac .name { width: 46%; font-size: .93rem; color: #1E293B; }
.fac .bar { height: 12px; border-radius: 6px; }
.fac .val { font-size: .8rem; color: #64748B; }
.up .bar { background: linear-gradient(90deg, #FDA4AF, #F43F5E); }
.down .bar { background: linear-gradient(90deg, #99F6E4, #14B8A6); }
.foot { text-align: center; color: #64748B; font-size: .82rem; margin-top: 26px; }
.foot a { color: #4F46E5; text-decoration: none; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- header
overall = data["AttritionFlag"].mean() * 100
st.markdown(f"""
<div class="hero">
  <h1>📉 Employee Attrition Risk Predictor</h1>
  <p>Enter an employee's details to estimate how likely they are to leave, and see what drives the risk.</p>
</div>
<div class="kpis">
  <div class="kpi"><div class="v">{len(data):,}</div><div class="l">Employees analysed</div></div>
  <div class="kpi pink"><div class="v">{overall:.1f}%</div><div class="l">Attrition rate</div></div>
  <div class="kpi teal"><div class="v">0.81</div><div class="l">Model ROC-AUC</div></div>
  <div class="kpi amber"><div class="v">{threshold:.2f}</div><div class="l">High-risk threshold</div></div>
</div>
""", unsafe_allow_html=True)

SAT = {1: "1 - Low", 2: "2 - Medium", 3: "3 - High", 4: "4 - Very High"}
WLB = {1: "1 - Bad", 2: "2 - Good", 3: "3 - Better", 4: "4 - Best"}

# ---------------------------------------------------------------- form
# Not a st.form: the job-role list must update as soon as the department changes
with st.container(border=True):
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section">👤 Personal</div>', unsafe_allow_html=True)
        age = st.slider("Age", 18, 60, 30)
        marital = st.selectbox("Marital status", ["Single", "Married", "Divorced"])
        distance = st.slider("Distance from home", 1, 29, 7)
        st.markdown('<div class="section">💼 Job</div>', unsafe_allow_html=True)
        department = st.selectbox("Department", sorted(data["Department"].unique()))
        roles = sorted(data.loc[data["Department"] == department, "JobRole"].unique())
        job_role = st.selectbox("Job role", roles)
        job_level = st.selectbox("Job level (1 junior - 5 senior)", [1, 2, 3, 4, 5])
        income = st.number_input("Monthly income", 1000, 20000, 5000, step=500)
        overtime = st.radio("Works overtime?", ["No", "Yes"], horizontal=True)
        travel = st.selectbox("Business travel", ["Non-Travel", "Travel_Rarely", "Travel_Frequently"])
    with c2:
        st.markdown('<div class="section">📈 Experience</div>', unsafe_allow_html=True)
        total_years = st.slider("Total working years", 0, 40, 8)
        years_company = st.slider("Years at this company", 0, 40, min(5, total_years))
        years_promo = st.slider("Years since last promotion", 0, 15, 1)
        num_companies = st.slider("Number of companies worked at before", 0, 9, 2)
        st.markdown('<div class="section">😊 Satisfaction</div>', unsafe_allow_html=True)
        job_sat = st.select_slider("Job satisfaction", options=[1, 2, 3, 4], value=3, format_func=SAT.get)
        env_sat = st.select_slider("Environment satisfaction", options=[1, 2, 3, 4], value=3, format_func=SAT.get)
        wlb = st.select_slider("Work-life balance", options=[1, 2, 3, 4], value=3, format_func=WLB.get)
    submitted = st.button("🔍 Predict attrition risk", use_container_width=True, type="primary")

PRETTY = {
    "OverTime_Yes": "Works overtime", "OverTime_No": "No overtime",
    "MaritalStatus_Single": "Single", "MaritalStatus_Married": "Married", "MaritalStatus_Divorced": "Divorced",
    "BusinessTravel_Travel_Frequently": "Travels frequently", "BusinessTravel_Non-Travel": "No business travel",
    "BusinessTravel_Travel_Rarely": "Travels rarely",
}
NUM_NAMES = {
    "Age": "age", "MonthlyIncome": "monthly income", "TotalWorkingYears": "total experience",
    "YearsAtCompany": "years at company", "YearsSinceLastPromotion": "years since last promotion",
    "NumCompaniesWorked": "number of past companies", "DistanceFromHome": "distance from home",
    "JobSatisfaction": "job satisfaction", "EnvironmentSatisfaction": "environment satisfaction",
    "WorkLifeBalance": "work-life balance", "JobLevel": "job level", "YearsInCurrentRole": "years in current role",
    "YearsWithCurrManager": "years with current manager", "TotalSatisfaction": "overall satisfaction",
    "TenureRatio": "share of career at this company", "YearsWithoutPromotionRatio": "time without promotion",
    "StockOptionLevel": "stock option level", "JobInvolvement": "job involvement",
}


def readable(name, z):
    """Turn a model feature name into plain English for this employee."""
    if name in num_features:
        return ("High " if z > 0 else "Low ") + NUM_NAMES.get(name, name)
    if name in PRETTY:
        return PRETTY[name]
    col, val = name.split("_", 1)
    return f"{col.replace('JobRole', 'Role').replace('EducationField', 'Education')}: {val}"


def factor_rows(series, zs, css):
    top = series.abs().max() or 1
    rows = ""
    for name, val in series.items():
        width = max(6, int(abs(val) / top * 100))
        sign = "+" if val > 0 else "−"
        rows += (f'<div class="fac {css}"><div class="name">{readable(name, zs[name])}</div>'
                 f'<div style="flex:1"><div class="bar" style="width:{width}%"></div></div>'
                 f'<div class="val">{sign}{abs(val):.2f}</div></div>')
    return rows


# ---------------------------------------------------------------- prediction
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
    message = {
        "High": "This employee looks likely to leave. Consider a stay interview soon.",
        "Medium": "Some warning signs. Worth keeping an eye on.",
        "Low": "This employee looks likely to stay.",
    }[level]
    icon = {"High": "🔴", "Medium": "🟠", "Low": "🟢"}[level]

    st.markdown(f"""
    <div class="result {level}">
      <div class="lvl">{icon} {level} risk</div>
      <div class="pct">{score * 100:.1f}%</div>
      <div class="msg">{message}</div>
    </div>
    <div class="gauge"><div class="mark" style="left:calc({score * 100:.1f}% - 3px)"></div></div>
    <div class="gauge-l"><span style="left:15%">Low (&lt;30%)</span><span style="left:{(30 + threshold * 100) / 2:.0f}%">Medium</span><span style="left:{(threshold * 100 + 100) / 2:.0f}%">High (&ge;{threshold * 100:.0f}%)</span></div>
    """, unsafe_allow_html=True)

    # Explain: which inputs push this employee's risk up or down the most
    model = pipe.named_steps["model"]
    if hasattr(model, "coef_"):
        z = pipe.named_steps["prep"].transform(X)
        z = z.toarray()[0] if hasattr(z, "toarray") else z[0]
        names = [n.replace("num__", "").replace("cat__", "") for n in pipe.named_steps["prep"].get_feature_names_out()]
        contrib = pd.Series(z * model.coef_[0], index=names).sort_values(ascending=False)
        zs = pd.Series(z, index=names)
        up = contrib[contrib > 0].head(5)
        down = contrib[contrib < 0].sort_values().head(5)
        col_up, col_down = st.columns(2)
        with col_up:
            st.markdown(f'<div class="card"><h4>⬆️ Increasing risk</h4>{factor_rows(up, zs, "up") or "None"}</div>',
                        unsafe_allow_html=True)
        with col_down:
            st.markdown(f'<div class="card"><h4>⬇️ Reducing risk</h4>{factor_rows(down, zs, "down") or "None"}</div>',
                        unsafe_allow_html=True)
    st.caption("The score is a relative risk score used to rank employees, not an exact probability. "
               "Bars show how strongly each factor pushes this employee's score up or down.")

st.markdown("""
<div class="foot">Built by Swetha · Logistic Regression model trained on the IBM HR Analytics dataset (1,470 employees)<br>
<a href="https://github.com/Swethasrini-1823/employee-attrition-analysis" target="_blank">View the full project on GitHub →</a></div>
""", unsafe_allow_html=True)
