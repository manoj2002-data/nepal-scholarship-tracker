import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Scholarship Tracker - Manoj", page_icon="🎓")

st.title("🎓 Nepal Scholarship Tracker")
st.subheader("For Nepali Students - Without Agents")
st.write("Made by Manoj Chaudhary | BCA | Aspiring Data Engineer")
st.write("This tracker shows which scholarships accept MOI instead of IELTS, and which country gives most funding.")

st.divider()

# Load data
df = pd.read_csv('Scholarships.csv')
df.columns = df.columns.str.strip()
for col in ['Needs_MOI','Needs_IELTS','Level','Country','Scholarship']:
    if col not in df.columns:
        df[col] = ''
if 'Amount_Euro' not in df.columns:
    df['Amount_Euro'] = 0
df['Amount_Euro'] = pd.to_numeric(df['Amount_Euro'], errors='coerce').fillna(0)

# Filter
st.sidebar.header("Filter Scholarships")
moi_filter = st.sidebar.selectbox("Show only:", ["All", "Accepts MOI", "Needs IELTS"])
level_filter = st.sidebar.selectbox("Level:", ["All", "Masters", "Bachelor", "Vocational"])

filtered = df.copy()
if moi_filter == "Accepts MOI":
    filtered = filtered[filtered['Needs_MOI'] == 'Yes']
if moi_filter == "Needs IELTS":
    filtered = filtered[filtered['Needs_IELTS'] == 'Yes']
if level_filter != "All":
    filtered = filtered[filtered['Level'] == level_filter]

st.subheader("📋 All Scholarships")
st.dataframe(filtered, use_container_width=True)

st.divider()

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Scholarships", len(df))
moi_count = df[df['Needs_MOI'] == 'Yes'].shape[0]
col2.metric("Accept MOI", f"{moi_count} / {len(df)}")
col3.metric("Highest Funding", f"€{int(df['Amount_Euro'].max()):,}")

st.divider()

st.subheader("📊 Scholarships by Country")
country_counts = df['Country'].value_counts()
st.bar_chart(country_counts)

st.subheader("💰 Scholarship Amount (Euro)")
st.bar_chart(df.set_index('Scholarship')['Amount_Euro'])

st.subheader("📈 Key Findings")
st.write("✅ 5 out of 10 scholarships accept MOI instead of IELTS")
st.write("✅ Erasmus Mundus gives highest: €33,600 for 2 years")
st.write("✅ Germany and Finland have most opportunities for Data Science")
st.write("✅ Turkiye Burslari is best for Bachelor - No IELTS needed")

st.divider()
st.write("**Why I built this:** After BCA, I saw Nepali students lose money to agents because there was no transparent data. This tracker makes scholarship data open for everyone.")
st.write("**GitHub:** github.com/manoj2002-data | **Portfolio:** manoj-chaudhary.com.np")
