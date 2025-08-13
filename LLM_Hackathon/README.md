# 🎓 HUJI Course Advisor — Gemini-Powered Elective Recommender

An interactive AI-powered recommendation system for **Hebrew University CS electives**, built with Streamlit and Google’s **Gemini LLM**.

This tool helps students choose suitable courses by analyzing:
- Their academic interests
- Course syllabuses
- Real student reviews (when available)

---

## 📂 Versions

We offer two versions of the recommendation system:

### 1. `rec_sys_without_drive_recs.py`  
✅ Uses only official **syllabus and course info**  
🚫 Ignores student-submitted reviews  
🧠 Lightweight and general-purpose  

### 2. `rec_sys_with_drive_recs.py`  
✅ Uses **syllabus info + student reviews** (interest level, difficulty, comments)  
🤖 Gemini takes reviews into account *if available*  
💡 Ideal for high-quality personalized recommendations

---


### 🤖 Example Response

🎯 Prompt:
> I'm interested in ML but do not want to take a final exam.

📋 Gemini's Response:

**1. 67618 Advanced Topics in Machine Learning**  
⭐ **Score**: 10/10  
**Explanation**: This course is explicitly about "Machine Learning" and its "theory." The grading is 100% based on presentations/seminars — no final exam. Note: it's advanced-level, likely for B.Sc. + M.Sc.

**2. 67509 Online Computing and Decision under Uncertainty**  
⭐ **Score**: 9/10  
**Explanation**: Relevant ML topics like online learning and reinforcement learning. Grading is based entirely on assignments — no final exam.

**3. 67518 Applied Data Privacy**  
⭐ **Score**: 9/10  
**Explanation**: Covers private machine learning and neural network protection. Grading is based on participation and team assignments. No exam.

✅ Gemini honored the constraint and gave well-justified recommendations aligned with the user’s intent.

 

<img src="assets/screenshot.png" width="1500">

---

## 🧰 Tech Stack

| Component      | Technology Used                                |
|----------------|-------------------------------------------------|
| 💡 LLM Engine   | [Gemini API (1.5 / 2.5)](https://ai.google.dev) |
| 🖥️ Frontend     | [Streamlit](https://streamlit.io/)              |
| 📊 Data         | CSV of syllabuses + student reviews (optional)  |
| 🔍 NLP Filtering| Gemini prompt-based column reduction            |
| 📄 Parsing      | Pandas, custom preprocessing scripts            |
| 🔐 Auth         | Google Service Account (JSON key)               |

> This project is designed for performance, explainability, and ease-of-use during live demos and real-world usage.


---

## 📝 How It Works

1. **Select your semester** and describe your interests.
2. **Optionally declare courses you've already taken**.
3. The app prepares a prompt and queries Gemini.
4. 💡 Gemini returns 3 recommended electives with scores and explanations.

---

## 💻 How to Run

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Add your Gemini API credentials
In order to access Gemini, you need to authenticate with a Google service account:
Place your .json credentials file (e.g.
hackathon-team-60_gen-lang-client-XXXX.json) inside the gemini_python/ directory.
Make sure to change the path to your .json credentials file in the gemini.py accordingly.

### Step 3: Run the app
To launch the course recommendation system:

🔹 If you want recommendations without student reviews:
```bash
streamlit run rec_sys_without_drive_recs.py
```

🔸 If you want recommendations with student reviews from the Drive:
```bash
streamlit run rec_sys_with_drive_recs.py
```


