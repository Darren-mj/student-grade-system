import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Student Grade System",
    page_icon="🎓",
    layout="centered"
)

# -----------------------------
# Custom Styling
# -----------------------------
st.markdown("""
<style>
.main-title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#1E3A8A;
}

.subtitle {
    text-align:center;
    color:gray;
    margin-bottom:25px;
}

.grade-card {
    background-color:#f8fafc;
    padding:20px;
    border-radius:15px;
    border-left:8px solid #2563EB;
    box-shadow:0px 4px 10px rgba(0,0,0,0.1);
}

.grade-text {
    font-size:28px;
    font-weight:bold;
}

.mark-text {
    font-size:22px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown(
    '<div class="main-title">🎓 Student Grade System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Calculate student grades instantly</div>',
    unsafe_allow_html=True
)

st.divider()

# -----------------------------
# Input Section
# -----------------------------
mark = st.number_input(
    "Enter Student Mark",
    min_value=0,
    max_value=100,
    value=50
)

# -----------------------------
# Button
# -----------------------------
if st.button("Calculate Grade", use_container_width=True):

    if mark >= 90:
        grade = "A"
        color = "green"
        remark = "🏆 Outstanding Performance"
    elif mark >= 80:
        grade = "B"
        color = "blue"
        remark = "⭐ Very Good Work"
    elif mark >= 70:
        grade = "C"
        color = "orange"
        remark = "👍 Good Job"
    elif mark >= 60:
        grade = "D"
        color = "gold"
        remark = "📚 Needs Improvement"
    else:
        grade = "E"
        color = "red"
        remark = "⚠️ More Practice Required"

    # Progress Bar
    st.subheader("Score Progress")
    st.progress(mark)

    st.write("")

    # Report Card
    st.markdown(f"""
    <div class="grade-card">
        <div class="mark-text">📊 Mark Obtained: <b>{mark}</b></div>
        <div class="grade-text" style="color:{color};">
            🎯 Grade: {grade}
        </div>
        <br>
        <div>{remark}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# -----------------------------
# Grade Table
# -----------------------------
st.subheader("📋 Grading Scale")

st.table({
    "Mark Range": [
        "90 - 100",
        "80 - 89",
        "70 - 79",
        "60 - 69",
        "Below 60"
    ],
    "Grade": [
        "A",
        "B",
        "C",
        "D",
        "E"
    ]
})