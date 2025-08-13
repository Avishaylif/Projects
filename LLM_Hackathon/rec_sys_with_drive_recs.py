# 📘 Streamlit App: Gemini-Powered HUJI Course Advisor

import pandas as pd
import streamlit as st
from gemini_python.gemini import init_model
import pre_proccess

# -----------------------
# UI CONFIGURATION
# -----------------------
st.set_page_config(page_title="HUJI Course Advisor", layout="wide")
st.markdown("""
    <style>
        .main {background-color: #f9f9f9;}
        .stTextArea textarea {font-size: 16px;}
    </style>
""", unsafe_allow_html=True)

st.title("🎓 HUJI Course Advisor")
st.markdown("""
Welcome to the **Hebrew University CS Course Recommender**!
Use this tool to find suitable elective courses based on your interests and constraints.
""")

# -----------------------
# STEP 1: Load and Preprocess Data
# -----------------------
@st.cache_data
def load_data(path="data/csv_with_reviews.csv"):
    return pd.read_csv(path)

data = load_data()
data = pre_proccess.remove_mandatory_courses("data/huji_cs_courses_final.csv")

semester = st.radio("📅 Choose your semester:", ["A", "B", "Yearly"], horizontal=True)
data = pre_proccess.remove_semester_courses(data, semester)

st.markdown(f"**📊 {len(data)} elective courses available for Semester {semester}**")

# -----------------------
# STEP 2: User Input
# -----------------------
student_question = st.text_area("Describe your interests, goals, or preferences:",
                                    placeholder="e.g. I'm a first-year student interested in data science or AI in semester B")

# -----------------------
# STEP 3: Auto-clean columns (hidden)
# -----------------------
if student_question.strip():
    # Initialize Gemini model, preferably a smaller one for column filtering
    gemini = init_model("gemini-2.5-flash-preview-05-20")
    smaller_model = init_model("gemini-1.5-pro")
    col_names = ", ".join(list(data.columns))
    col_filter_prompt = f"You are a data cleaner. The student asked: '{student_question}'. These are the columns: {col_names}. Which columns can we safely remove without hurting the advisor's answer? Return a list of column names only."
    columns_to_remove = smaller_model.ask(col_filter_prompt)
    columns_to_remove = [col.strip() for col in columns_to_remove.split(',') if col.strip() in data.columns]
    data = pre_proccess.remove_columns(data, columns_to_remove)

# -----------------------
# STEP 4: Format Data into Context
# -----------------------
context = data.to_string(index=False)

final_prompt = f"""
You are an expert academic advisor for Hebrew University students.

A student has asked the following question:
"{student_question}"

You have access to a list of available course offerings. Each course includes its number, name, description, topics, and additional information such as semester, credits, and grading method.

**Your task is to carefully review the courses below and recommend the most suitable ones.**

Please follow these rules:
- Recommend only courses that are aligned with the student's question.
- Respect strict constraints (e.g., semester availability, year eligibility, language).
- Do not invent information not provided in the course list.
- Provide a brief, clear explanation for each recommended course.
If you violated one of the constraints, you must say so.

Don't completely ignore rows with NaN values, but be careful with them.

Courses:
{context}

Now, please list the top 3 recommended courses, score them from 1-10/10 and explain your choices, if you used an existing recommendation add to the explanation.
If there are no matching courses specify it as well.

"""

# -----------------------
# STEP 5: Ask Gemini
# -----------------------
if st.button("🚀 Get My Course Recommendations"):
    with st.spinner("Asking Gemini for recommendations..."):
        response = gemini.ask(final_prompt)
        st.markdown("### 📋 Gemini's Recommendations")
        st.success(response)
