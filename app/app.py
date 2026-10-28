
import sys
import re
from pathlib import Path

import streamlit as st
import time
import random
# Find the project and src folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from predict import predict_placement

st.set_page_config(
    page_title="AI Placement Predictor",
    page_icon="🎓",
    layout="centered"
)

# ---------- FUTURISTIC UI THEME ----------
st.markdown("""
<style>
/* Main application background */
.stApp {
    background:
        radial-gradient(ellipse at top left, #242052 0%, transparent 45%),
        radial-gradient(ellipse at bottom right, #103442 0%, transparent 40%),
        #080B16;
    color: #E5E7EB;
}

/* Main content width and spacing */
.block-container {
    max-width: 1050px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Main title */
h1 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #C4B5FD !important;
}

/* Regular text */
p, label, .stMarkdown {
    color: #D1D5DB;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #111629;
    border: 1px solid #292F48;
    border-radius: 14px;
    padding: 7px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #B8C1D9;
    border-radius: 10px;
    padding: 12px 18px;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #7C3AED, #4F46E5);
    color: white !important;
}

/* Form and chat containers */
[data-testid="stForm"],
[data-testid="stChatMessage"] {
    background: rgba(20, 26, 47, 0.88);
    border: 1px solid #303955;
    border-radius: 16px;
    padding: 18px;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #151B2F !important;
    color: #F9FAFB !important;
    border: 1px solid #394563 !important;
    border-radius: 10px !important;
}

/* Dropdowns and select boxes */
[data-baseweb="select"] > div {
    background-color: #151B2F;
    border-color: #394563;
    border-radius: 10px;
    color: #FFFFFF;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #7C3AED, #4F46E5);
    color: white;
    border: 1px solid #8B5CF6;
    border-radius: 12px;
    padding: 0.65rem 1.2rem;
    font-weight: 700;
    transition: all 0.2s ease;
}

/* Hover effect */
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border-color: #22D3EE;
    color: #FFFFFF;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.3);
    transform: translateY(-2px);
}

/* Info and prediction messages */
[data-testid="stAlert"] {
    background: #151B2F;
    border: 1px solid #3D4770;
    border-radius: 12px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #171D34, #101426);
    border: 1px solid #343D5D;
    border-radius: 14px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #A5B4FC !important;
}

[data-testid="stMetricValue"] {
    color: #67E8F9 !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    background: #151B2F;
    border: 1px solid #4F46E5;
    border-radius: 14px;
}

/* Sliders */
.stSlider [data-baseweb="slider"] div {
    color: #A78BFA;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Sidebar, if used later */
[data-testid="stSidebar"] {
    background: #0D1223;
    border-right: 1px solid #292F48;
}
</style>
""", unsafe_allow_html=True)
# ---------- END FUTURISTIC UI THEME ----------


st.title("🎓 AI Placement Predictor")
st.write("Predict placement outcomes using your trained ML model.")

st.info(
    "🤖 My AI predicts your placement. "
    "HR predicts your unemployment. Let's see who's smarter. 💀"
)
st.info(
    "⚠️ If the AI says you're not getting placed, "
    "don't blame me guys. I guess you'll get another reason to put the blame on. 😂"
)
JOKES = [
    "🔍 Checking if your CGPA and your confidence are on speaking terms...",
    "📞 Calling HR... HR has blocked this number.",
    "🧠 Calculating your chances... even the calculator is nervous.",
    "💀 Asking your backlogs for a character certificate...",
    "🤖 AI is working hard. Unlike your attendance.",
    "📄 Scanning your resume for actual experience...",
    "☕ Brewing coffee for the placement prediction committee...",
    "🚨 Warning: Overconfidence detected in the input data!",
    "🎯 Checking whether your skills match your expectations...",
    "🙏 Consulting the Placement Gods. Please wait..."
]


def predict_with_roasting(student_data):
    joke_placeholder = st.empty()

    with st.spinner("Your career is loading... 💀"):
        for joke in random.sample(JOKES, 3):
            joke_placeholder.warning(joke)
            time.sleep(0.8)

        result = predict_placement(student_data)

    joke_placeholder.empty()
    return result

# Default values used when chat messages omit details
DEFAULT_STUDENT = {
    "Age": 21,
    "Gender": "Female",
    "Branch": "CSE",
    "CGPA": 7.0,
    "Attendance_Percentage": 75,
    "DSA_Problems_Solved": 100,
    "Aptitude_Score": 60,
    "Communication_Score": 60,
    "Projects_Count": 2,
    "Internships_Count": 0,
    "Certifications_Count": 1,
    "Open_Source_Contributions": 0,
    "GitHub_Contributions": 100,
    "LinkedIn_Activity_Score": 50,
    "Hackathons_Participated": 0,
    "Competitive_Programming_Rating": 800,
    "Study_Hours_Per_Week": 10,
    "Soft_Skills_Score": 60,
    "Leadership_Experience": "No",
    "Extracurricular_Activities": 0
}


def extract_number(message, keywords, default):
    """Extract a number appearing before or after a keyword."""
    pattern_before = (
        rf"\b(\d+(?:\.\d+)?)\s*(?:{keywords})\b"
    )
    pattern_after = (
        rf"\b(?:{keywords})\b\s*(?:is|of|:|=)?\s*"
        rf"(\d+(?:\.\d+)?)"
    )

    match = re.search(pattern_before, message, re.IGNORECASE)

    if not match:
        match = re.search(pattern_after, message, re.IGNORECASE)

    if match:
        return float(match.group(1))

    return default


def parse_student_message(message):
    """Convert a chat message into model input features."""
    text = message.lower()
    student = DEFAULT_STUDENT.copy()

    numeric_fields = {
        "Age": (r"age", 16, 60, int),
        "CGPA": (r"cgpa|gpa", 0, 10, float),
        "Attendance_Percentage": (
            r"attendance(?:\s+percentage)?", 0, 100, float
        ),
        "DSA_Problems_Solved": (
            r"dsa\s+problems?(?:\s+solved)?|problems?\s+solved",
            0, 1000000, int
        ),
        "Aptitude_Score": (
            r"aptitude(?:\s+score)?", 0, 100, int
        ),
        "Communication_Score": (
            r"communication(?:\s+score)?", 0, 100, int
        ),
        "Projects_Count": (
            r"projects?(?:\s+completed)?", 0, 1000000, int
        ),
        "Internships_Count": (
            r"internships?", 0, 1000000, int
        ),
        "Certifications_Count": (
            r"certifications?", 0, 1000000, int
        ),
        "Open_Source_Contributions": (
            r"open[\s-]*source(?:\s+contributions?)?",
            0, 1000000, int
        ),
        "GitHub_Contributions": (
            r"github(?:\s+contributions?)?",
            0, 1000000, int
        ),
        "LinkedIn_Activity_Score": (
            r"linkedin(?:\s+activity)?(?:\s+score)?",
            0, 100, int
        ),
        "Hackathons_Participated": (
            r"hackathons?(?:\s+participated)?",
            0, 1000000, int
        ),
        "Competitive_Programming_Rating": (
            r"competitive\s+programming(?:\s+rating)?|cp\s+rating",
            0, 1000000, int
        ),
        "Study_Hours_Per_Week": (
            r"study\s+hours?(?:\s+per\s+week)?",
            0, 168, int
        ),
        "Soft_Skills_Score": (
            r"soft\s+skills?(?:\s+score)?",
            0, 100, int
        ),
        "Extracurricular_Activities": (
            r"extracurricular(?:\s+activities)?",
            0, 1000000, int
        )
    }

    for field, (keywords, minimum, maximum, converter) in numeric_fields.items():
        value = extract_number(message, keywords, student[field])
        value = max(minimum, min(maximum, value))
        student[field] = converter(value)

    # Identify engineering branch
    branches = {
        "cse": "CSE",
        "computer science": "CSE",
        "information technology": "IT",
        "mechanical": "Mechanical",
        "civil": "Civil",
        "chemical": "Chemical",
        "electronics and communication": "ECE",
        "ece": "ECE",
        "eee": "EEE",
        "aiml": "AIML",
        "ai ml": "AIML"
    }

    for keyword, branch in branches.items():
        if keyword in text:
            student["Branch"] = branch
            break

    # Identify gender when explicitly mentioned
    if re.search(r"\b(female|woman|girl)\b", text):
        student["Gender"] = "Female"
    elif re.search(r"\b(male|man|boy)\b", text):
        student["Gender"] = "Male"

    # Identify leadership experience
    if re.search(r"\b(no leadership|no leadership experience)\b", text):
        student["Leadership_Experience"] = "No"
    elif re.search(r"\b(leadership experience|team leader|led a team)\b", text):
        student["Leadership_Experience"] = "Yes"

    return student



# ---------------- CAREER DASHBOARD HELPERS ----------------
def build_skill_analysis(student_data):
    """Create transparent, illustrative skill benchmarks from the profile."""
    targets = [
        ("CGPA", "CGPA", 8.0, "Strengthen core subjects and keep semester results consistent."),
        ("Attendance", "Attendance_Percentage", 80, "Build a consistent attendance and study routine."),
        ("DSA practice", "DSA_Problems_Solved", 150, "Practice DSA regularly and review time and space complexity."),
        ("Aptitude", "Aptitude_Score", 70, "Practice quantitative aptitude, reasoning, and timed questions."),
        ("Communication", "Communication_Score", 70, "Explain projects aloud and practise mock interviews."),
        ("Projects", "Projects_Count", 3, "Build a substantial project and document its features and results."),
        ("Internships", "Internships_Count", 1, "Prepare a focused CV and apply to relevant internships."),
        ("Certifications", "Certifications_Count", 2, "Choose role-relevant certifications with practical work."),
        ("Open-source contributions", "Open_Source_Contributions", 5, "Start with beginner-friendly issues or documentation fixes."),
        ("GitHub contributions", "GitHub_Contributions", 300, "Keep projects organized and contribute consistently."),
        ("LinkedIn activity", "LinkedIn_Activity_Score", 60, "Improve your profile and share meaningful project updates."),
        ("Hackathons", "Hackathons_Participated", 1, "Try a hackathon to practise teamwork and rapid prototyping."),
        ("Competitive programming", "Competitive_Programming_Rating", 1000, "Practise contests and review problems you could not solve."),
        ("Study hours per week", "Study_Hours_Per_Week", 15, "Create a realistic weekly schedule for coding and revision."),
        ("Soft skills", "Soft_Skills_Score", 70, "Practise teamwork, clear communication, and structured problem-solving."),
        ("Extracurricular activities", "Extracurricular_Activities", 2, "Choose activities that demonstrate collaboration or initiative."),
    ]
    items = []
    for label, key, target, advice in targets:
        actual = float(student_data.get(key, 0) or 0)
        progress = min(actual / target, 1.0) if target else 1.0
        items.append({
            "label": label,
            "key": key,
            "actual": actual,
            "target": target,
            "progress": progress,
            "gap": max(target - actual, 0),
            "advice": advice,
        })
    return items


def show_career_dashboard(student_data, prediction_result):
    """Render the full dashboard after a successful placement prediction."""
    st.markdown("---")
    st.markdown("## 🧭 Student Career Dashboard")
    st.caption("Your placement estimate, skill benchmarks, and suggested next steps.")

    status = prediction_result["prediction"]
    probability = float(prediction_result["placement_probability"])
    status_icon = "✅" if status == "Placed" else "⚠️"

    top1, top2, top3 = st.columns(3)
    top1.metric("Predicted status", f"{status_icon} {status}")
    top2.metric("Model-estimated probability", f"{probability:.2f}%")
    skill_items = build_skill_analysis(student_data)
    needs_work = [item for item in skill_items if item["gap"] > 0]
    top3.metric("Priority areas", len(needs_work))

    st.info(
        "The placement probability is the model's estimate, not a guarantee. "
        "Skill targets below are illustrative project benchmarks, not official employer cutoffs."
    )

    st.markdown("### 📊 Skill benchmark overview")
    left, right = st.columns(2)
    for index, item in enumerate(skill_items):
        target_col = left if index % 2 == 0 else right
        with target_col:
            with st.container(border=True):
                label_col, value_col = st.columns([3, 1])
                label_col.markdown(f"**{item['label']}**")
                label_col.caption(
                    f"{item['actual']:g} / {item['target']:g} target"
                )
                value_col.metric(
                    "Progress",
                    f"{item['progress'] * 100:.0f}%"
                )
                st.progress(item["progress"])
                if item["gap"] == 0:
                    st.caption("✅ Reference target met")
                else:
                    st.caption("🎯 Opportunity to improve")

    st.markdown("### 💡 Improvement priorities")
    # Sort by percentage progress, so the least-met benchmarks appear first.
    priority_items = sorted(
        needs_work,
        key=lambda item: (item["progress"], -item["gap"])
    )
    if priority_items:
        for number, item in enumerate(priority_items[:5], start=1):
            with st.container(border=True):
                st.markdown(f"**{number}. Improve {item['label']}**")
                st.write(item["advice"])
                st.caption(
                    f"Current: {item['actual']:g} · "
                    f"Reference target: {item['target']:g}"
                )
    else:
        st.success(
            "This profile meets all the current illustrative targets. "
            "Consider tailoring targets to a specific job role."
        )

    st.markdown("### 🗓️ Suggested 8-week roadmap")
    roadmap = [
        ("Weeks 1–2", "Build consistency", "Set a weekly routine for DSA, aptitude, and revising core CS concepts."),
        ("Weeks 3–4", "Strengthen your portfolio", "Improve one project, add a clear README, screenshots, and setup instructions."),
        ("Weeks 5–6", "Practise interviews", "Complete mock interviews and practise explaining your projects and decisions."),
        ("Weeks 7–8", "Prepare applications", "Polish your CV and professional profiles; apply to suitable internships and entry-level opportunities."),
    ]
    for period, heading, details in roadmap:
        with st.expander(f"{period} · {heading}", expanded=(period == "Weeks 1–2")):
            st.write(details)
            relevant = [
                item for item in priority_items
                if (
                    ("DSA" in item["label"] and period == "Weeks 1–2")
                    or ("Aptitude" in item["label"] and period == "Weeks 1–2")
                    or ("Projects" in item["label"] and period == "Weeks 3–4")
                    or ("Communication" in item["label"] and period == "Weeks 5–6")
                    or ("Internships" in item["label"] and period == "Weeks 7–8")
                )
            ]
            if relevant:
                st.caption("Related focus: " + ", ".join(x["label"] for x in relevant))

    with st.expander("Review the student profile used"):
        st.json(student_data)

    st.caption(
        "Research note: this is a recommendation layer using hand-set benchmarks. "
        "The placement model was trained on synthetic data; results should not be treated "
        "as verified real-world placement probabilities."
    )


# Two separate ways to use the model
form_tab, chat_tab = st.tabs([
    "📝 Form Prediction",
    "💬 Chat with AI"
])

# ---------------- FORM PREDICTION ----------------
with form_tab:
    st.subheader("Student Details")
    st.caption("Enter all features manually.")

    with st.form("placement_form"):
        age = st.number_input("Age", 16, 60, 21)
        gender = st.selectbox("Gender", ["Female", "Male"])
        branch = st.selectbox(
            "Engineering Branch",
            ["CSE", "IT", "AIML", "ECE", "EEE",
             "Mechanical", "Civil", "Chemical"]
        )
        cgpa = st.number_input(
            "CGPA", 0.0, 10.0, 8.0, step=0.1
        )
        attendance = st.slider("Attendance (%)", 0, 100, 80)

        dsa = st.number_input("DSA Problems Solved", 0, value=150)
        aptitude = st.slider("Aptitude Score", 0, 100, 70)
        communication = st.slider("Communication Score", 0, 100, 70)
        projects = st.number_input("Projects Completed", 0, value=2)
        internships = st.number_input("Internships", 0, value=1)
        certifications = st.number_input("Certifications", 0, value=2)
        open_source = st.number_input("Open Source Contributions", 0, value=5)
        github = st.number_input("GitHub Contributions", 0, value=300)
        linkedin = st.slider("LinkedIn Activity Score", 0, 100, 50)
        hackathons = st.number_input("Hackathons Participated", 0, value=1)
        cp_rating = st.number_input(
            "Competitive Programming Rating", 0, value=1000
        )
        study_hours = st.number_input(
            "Study Hours Per Week", 0, 168, 20
        )
        soft_skills = st.slider("Soft Skills Score", 0, 100, 70)
        leadership = st.selectbox(
            "Leadership Experience", ["Yes", "No"]
        )
        extracurricular = st.number_input(
            "Extracurricular Activities", 0, value=2
        )

        form_submitted = st.form_submit_button(
            "Predict Placement", use_container_width=True
        )

    if form_submitted:
        student_data = {
            "Age": age,
            "Gender": gender,
            "Branch": branch,
            "CGPA": cgpa,
            "Attendance_Percentage": attendance,
            "DSA_Problems_Solved": dsa,
            "Aptitude_Score": aptitude,
            "Communication_Score": communication,
            "Projects_Count": projects,
            "Internships_Count": internships,
            "Certifications_Count": certifications,
            "Open_Source_Contributions": open_source,
            "GitHub_Contributions": github,
            "LinkedIn_Activity_Score": linkedin,
            "Hackathons_Participated": hackathons,
            "Competitive_Programming_Rating": cp_rating,
            "Study_Hours_Per_Week": study_hours,
            "Soft_Skills_Score": soft_skills,
            "Leadership_Experience": leadership,
            "Extracurricular_Activities": extracurricular
        }

        try:
            result = predict_with_roasting(student_data)
            st.session_state.last_student_data = student_data.copy()
            st.session_state.last_prediction_result = result.copy()
            show_career_dashboard(student_data, result)
        except Exception as error:
            st.error(f"Prediction failed: {error}")


# ---------------- CHAT WITH AI ----------------
with chat_tab:
    st.subheader("Chat with Placement AI")
    st.write(
        "Describe your student profile in your own words. "
        "For example: I'm a CSE student with 8.2 CGPA, "
        "200 DSA problems solved, and one internship."
    )

    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    if st.button("Clear chat"):
        st.session_state.chat_messages = []

    # Display previous chat messages
    for chat in st.session_state.chat_messages:
        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])

    user_message = st.chat_input(
        "Describe the student's details...",
        key="placement_chat_input"
    )

    if user_message:
        st.session_state.chat_messages.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.markdown(user_message)

        student_data = parse_student_message(user_message)

        with st.chat_message("assistant"):
            try:
                result = predict_with_roasting(student_data)

                st.session_state.last_prediction_result = result.copy()
                show_career_dashboard(student_data, result)

                with st.expander("Review details used for prediction"):
                    st.write(student_data)
                    st.warning(
                        "Any details not recognized in your message "
                        "were filled using sample defaults. Review these "
                        "values before relying on the result."
                    )

                answer = (
                    f'Predicted status: {result["prediction"]}\n\n'
                    f'Model-estimated placement probability: '
                    f'{result["placement_probability"]:.2f}%\n\n'
                    "Review the details used for prediction. "
                    "Unspecified or unrecognized details may use defaults."
                )

            except Exception as error:
                answer = f"Prediction failed: {error}"
                st.error(answer)

        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": answer
        })
