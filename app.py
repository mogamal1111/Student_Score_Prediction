import streamlit as st
import pandas as pd
import joblib
import time
import plotly.graph_objects as go

# ============================
# Page Config
# ============================
st.set_page_config(
    page_title="Student Score Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================
# Custom CSS (glassmorphism + gradient + animations)
# ============================
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
}

/* Animated gradient background */
.stApp {
    background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #1a1a2e);
    background-size: 400% 400%;
    animation: gradientShift 18s ease infinite;
}

@keyframes gradientShift {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* Glass card effect */
.glass-card {
    background: rgba(255, 255, 255, 0.07);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    padding: 1.8rem 2rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 8px 32px rgba(0,0,0,0.25);
    animation: fadeInUp 0.7s ease;
}

@keyframes fadeInUp {
    from {opacity: 0; transform: translateY(25px);}
    to {opacity: 1; transform: translateY(0);}
}

/* Title */
.hero-title {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(90deg, #00c6ff, #0072ff, #00c6ff);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shine 4s linear infinite, fadeInUp 0.8s ease;
    text-align: center;
    margin-bottom: 0;
}

@keyframes shine {
    to { background-position: 200% center; }
}

.hero-subtitle {
    text-align: center;
    color: rgba(255,255,255,0.75);
    font-size: 1.05rem;
    margin-top: 0.3rem;
    margin-bottom: 2rem;
    animation: fadeInUp 1s ease;
}

/* Section headers */
.section-header {
    color: #00c6ff;
    font-weight: 600;
    font-size: 1.15rem;
    margin-bottom: 0.6rem;
    border-left: 4px solid #00c6ff;
    padding-left: 10px;
}

/* Predict button */
div.stButton > button, div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    font-weight: 600;
    font-size: 1.05rem;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 1.5rem;
    width: 100%;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0,114,255,0.4);
}

div.stButton > button:hover, div.stFormSubmitButton > button:hover {
    transform: translateY(-3px) scale(1.01);
    box-shadow: 0 8px 25px rgba(0,198,255,0.6);
}

/* Metric card */
.result-card {
    text-align: center;
    padding: 2rem;
    border-radius: 20px;
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255,255,255,0.15);
    animation: popIn 0.6s cubic-bezier(0.26, 1.36, 0.44, 1);
}

@keyframes popIn {
    0% {opacity: 0; transform: scale(0.85);}
    100% {opacity: 1; transform: scale(1);}
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(10, 15, 25, 0.85);
    backdrop-filter: blur(10px);
}

/* Divider glow */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #00c6ff, transparent);
    margin: 1.5rem 0;
}

footer {visibility: hidden;}

/* ===== TEXT / LABEL CONTRAST FIXES ===== */

/* All widget labels (slider, selectbox, radio, number_input, select_slider) */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
.stSlider label,
.stSelectbox label,
.stRadio label,
.stNumberInput label {
    color: #f5f7fa !important;
    font-weight: 500 !important;
    font-size: 0.98rem !important;
}

/* General markdown / paragraph text */
.stMarkdown p, .stMarkdown li, .stMarkdown span {
    color: rgba(255,255,255,0.9) !important;
}

/* Radio & selectbox option text */
[data-testid="stRadio"] label span,
[data-testid="stSelectbox"] div,
.stSelectbox div[data-baseweb="select"] span {
    color: #f5f7fa !important;
}

/* Slider min/max/current value text */
[data-testid="stSlider"] div,
[data-testid="stTickBar"] div {
    color: rgba(255,255,255,0.85) !important;
}

/* Select slider labels (Low/Medium/High) */
[data-baseweb="slider"] div {
    color: #f5f7fa !important;
}

/* Tabs text */
button[data-baseweb="tab"] p {
    color: rgba(255,255,255,0.75) !important;
    font-weight: 600 !important;
}
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #00c6ff !important;
}

/* Number input box text */
.stNumberInput input, .stTextInput input {
    color: #ffffff !important;
    background-color: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
}

/* Number input +/- stepper buttons */
.stNumberInput button {
    background-color: rgba(255,255,255,0.12) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
}
.stNumberInput button svg {
    fill: #ffffff !important;
}
.stNumberInput button:hover {
    background-color: rgba(0,198,255,0.35) !important;
}

/* Generic fallback: any button icon inside inputs (selectbox arrows, etc.) */
[data-testid="stNumberInputStepDown"] svg,
[data-testid="stNumberInputStepUp"] svg,
.stSelectbox svg {
    fill: #ffffff !important;
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: #f5f7fa !important;
}

/* Headings h1-h4 fallback color */
h1, h2, h3, h4 {
    color: #ffffff !important;
}

/* DataFrame / table styling to match dark theme */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}
[data-testid="stDataFrame"] div[class*="glideDataEditor"],
[data-testid="stDataFrame"] canvas {
    background-color: transparent !important;
}
</style>
""", unsafe_allow_html=True)

# ============================
# Load Model
# ============================
@st.cache_resource
def load_model():
    return joblib.load("student_score_model.pkl")

model = load_model()

# ============================
# Sidebar
# ============================
with st.sidebar:
    st.markdown("### About This Project")
    st.markdown(
        "This app predicts a student's **exam score** using a "
        "Machine Learning model trained on real academic performance data."
    )
    st.markdown("---")
    st.markdown("**Model:** Multiple Linear Regression")
    st.markdown(
        "**R² Score:** <span style='color:#00e5ff; font-weight:700;'>77%</span>",
        unsafe_allow_html=True
    )
    st.markdown(
        "**MAE:** <span style='color:#00e5ff; font-weight:700;'>0.45</span>",
        unsafe_allow_html=True
    )
    st.markdown("---")
    st.markdown("**Built by Mohamed Gamal**")
    st.markdown("[GitHub](https://github.com/mogamal1111) • [LinkedIn](https://www.linkedin.com/in/mohamed-gamal-85795735b)")

# ============================
# Hero Header
# ============================
st.markdown('<div class="hero-title">🎓 Student Exam Score Predictor</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">AI-powered prediction based on study habits, environment, and performance history</div>',
    unsafe_allow_html=True
)

# ============================
# Input Form (Tabs for cleaner UX)
# ============================
tab1, tab2, tab3 = st.tabs(["Study & Academics", "Background", "Lifestyle"])

with st.form("prediction_form"):

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    student_name = st.text_input("Student name", placeholder="Enter student's full name")
    st.markdown('</div>', unsafe_allow_html=True)

    with tab1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            hours = st.slider("Hours studied per week", 0, 100, 20)
            previous_scores = st.slider("Previous scores", 0, 100, 70)
            tutoring = st.number_input("Tutoring sessions", min_value=0, max_value=20, value=1)
        with col2:
            attendance = st.slider("Attendance (%)", 0, 100, 85)
            motivation = st.select_slider("Motivation level", options=["Low", "Medium", "High"], value="Medium")
            teacher_quality = st.select_slider("Teacher quality", options=["Low", "Medium", "High"], value="Medium")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        col3, col4 = st.columns(2)
        with col3:
            parental_involvement = st.select_slider("Parental involvement", options=["Low", "Medium", "High"], value="Medium")
            access_to_resources = st.select_slider("Access to resources", options=["Low", "Medium", "High"], value="Medium")
            family_income = st.select_slider("Family income", options=["Low", "Medium", "High"], value="Medium")
        with col4:
            parental_education = st.selectbox("Parental education level", ["High School", "College", "Postgraduate"])
            distance = st.selectbox("Distance from home", ["Near", "Moderate", "Far"])
            school_type = st.selectbox("School type", ["Public", "Private"])
        col5, col6 = st.columns(2)
        with col5:
            peer_influence = st.selectbox("Peer influence", ["Positive", "Neutral", "Negative"])
        with col6:
            gender = st.selectbox("Gender", ["Male", "Female"])
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        col7, col8, col9 = st.columns(3)
        with col7:
            sleep_hours = st.slider("Sleep hours/day", 0, 12, 7)
        with col8:
            physical_activity = st.slider("Physical activity (hrs/week)", 0, 20, 3)
        with col9:
            internet = st.radio("Internet access?", ["Yes", "No"], horizontal=True)

        col10, col11 = st.columns(2)
        with col10:
            extracurricular = st.radio("Extracurricular activities?", ["Yes", "No"], horizontal=True)
        with col11:
            learning_disabilities = st.radio("Learning disabilities?", ["Yes", "No"], horizontal=True)
        st.markdown('</div>', unsafe_allow_html=True)

    submitted = st.form_submit_button("Predict My Score")

# ============================
# Prediction Logic + Animation
# ============================
if submitted:

    if not student_name or not student_name.strip():
        st.warning("Please enter the student's name before predicting.")
        st.stop()

    level_map = {"Low": 0, "Medium": 1, "High": 2}
    education_map = {"High School": 0, "College": 1, "Postgraduate": 2}
    distance_map = {"Near": 0, "Moderate": 1, "Far": 2}
    binary_map = {"Yes": 1, "No": 0}

    input_data = pd.DataFrame([{
        "Hours_Studied": hours,
        "Attendance": attendance,
        "Parental_Involvement": level_map[parental_involvement],
        "Access_to_Resources": level_map[access_to_resources],
        "Extracurricular_Activities": binary_map[extracurricular],
        "Sleep_Hours": sleep_hours,
        "Previous_Scores": previous_scores,
        "Motivation_Level": level_map[motivation],
        "Internet_Access": binary_map[internet],
        "Tutoring_Sessions": tutoring,
        "Family_Income": level_map[family_income],
        "Teacher_Quality": level_map[teacher_quality],
        "School_Type": 1 if school_type == "Private" else 0,
        "Physical_Activity": physical_activity,
        "Learning_Disabilities": binary_map[learning_disabilities],
        "Parental_Education_Level": education_map[parental_education],
        "Distance_from_Home": distance_map[distance],
        "Gender": 1 if gender == "Female" else 0,
        "Peer_Influence_Neutral": 1 if peer_influence == "Neutral" else 0,
        "Peer_Influence_Positive": 1 if peer_influence == "Positive" else 0,
    }])

    try:
        input_data = input_data[model.feature_names_in_]
    except AttributeError:
        pass

    # "Thinking" animation for a more premium feel
    progress_text = "Analyzing student profile..."
    my_bar = st.progress(0, text=progress_text)
    steps = [
        (25, "Processing academic data..."),
        (55, "Running prediction model..."),
        (85, "Finalizing results..."),
        (100, "Done!")
    ]
    for pct, txt in steps:
        time.sleep(0.35)
        my_bar.progress(pct, text=txt)
    time.sleep(0.2)
    my_bar.empty()

    prediction = model.predict(input_data)[0]
    prediction = max(0, min(100, prediction))

    st.markdown("<hr>", unsafe_allow_html=True)

    result_col, gauge_col = st.columns([1, 1.3])

    if prediction >= 85:
        msg, color = "Excellent performance predicted", "#00e676"
    elif prediction >= 70:
        msg, color = "Good performance predicted", "#00c6ff"
    elif prediction >= 50:
        msg, color = "Average — room to improve", "#ffb300"
    else:
        msg, color = "Low performance predicted", "#ff5252"

    with result_col:
        st.markdown(f"""
        <div class="result-card">
            <p style="color:rgba(255,255,255,0.7); font-size:1rem; margin-bottom:0;">Predicted Exam Score</p>
            <p style="font-size:3.4rem; font-weight:800; color:{color}; margin:0.2rem 0; text-shadow: 0 0 18px {color}66;">{prediction:.1f}</p>
            <p style="color:rgba(255,255,255,0.9);">{msg}</p>
        </div>
        """, unsafe_allow_html=True)

    with gauge_col:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=prediction,
            number={'suffix': " / 100", 'font': {'color': 'white', 'size': 36}},
            gauge={
                'axis': {'range': [0, 100], 'tickcolor': "white"},
                'bar': {'color': color},
                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 0,
                'steps': [
                    {'range': [0, 50], 'color': 'rgba(255,82,82,0.25)'},
                    {'range': [50, 70], 'color': 'rgba(255,179,0,0.25)'},
                    {'range': [70, 85], 'color': 'rgba(0,198,255,0.25)'},
                    {'range': [85, 100], 'color': 'rgba(0,230,118,0.25)'}
                ],
            }
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font={'color': "white"},
            height=280,
            margin=dict(l=20, r=20, t=30, b=10)
        )
        st.plotly_chart(fig, use_container_width=True)

    # ============================
    # Student Data Summary Table
    # ============================
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(
        f'<div class="section-header" style="margin-bottom:1rem;">Student Profile — {student_name.strip()}</div>',
        unsafe_allow_html=True
    )

    summary_rows = [
        ("Student Name", student_name.strip()),
        ("Predicted Exam Score", f"{prediction:.1f} / 100"),
        ("Hours Studied / Week", hours),
        ("Attendance", f"{attendance}%"),
        ("Previous Scores", previous_scores),
        ("Tutoring Sessions", tutoring),
        ("Motivation Level", motivation),
        ("Teacher Quality", teacher_quality),
        ("Parental Involvement", parental_involvement),
        ("Access to Resources", access_to_resources),
        ("Family Income", family_income),
        ("Parental Education Level", parental_education),
        ("Distance from Home", distance),
        ("School Type", school_type),
        ("Peer Influence", peer_influence),
        ("Gender", gender),
        ("Sleep Hours / Day", sleep_hours),
        ("Physical Activity (hrs/week)", physical_activity),
        ("Internet Access", internet),
        ("Extracurricular Activities", extracurricular),
        ("Learning Disabilities", learning_disabilities),
    ]
    summary_df = pd.DataFrame(summary_rows, columns=["Attribute", "Value"])

    st.markdown('<div class="glass-card" style="padding:0.5rem 1.5rem;">', unsafe_allow_html=True)
    st.dataframe(
        summary_df,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Attribute": st.column_config.TextColumn("Attribute", width="medium"),
            "Value": st.column_config.TextColumn("Value", width="medium"),
        }
    )
    st.markdown('</div>', unsafe_allow_html=True)


# ============================
# Footer
# ============================
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:rgba(255,255,255,0.5); font-size:0.85rem;'>"
    "Built with ❤️ using Streamlit & Scikit-learn • Model: Multiple Linear Regression (R² = 0.77)<br>"
    "by <b>Mohamed Gamal</b> — Machine Learning & Deep Learning Engineer"
    "</p>",
    unsafe_allow_html=True
)