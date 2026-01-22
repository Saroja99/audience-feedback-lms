import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sentiment_engine import analyze_feedback

# Page configuration
st.set_page_config(
    page_title="College LMS Feedback System",
    layout="centered"
)

st.title("📚 College LMS – Audience Feedback Analysis")

# Role selection
role = st.selectbox("Login As", ["Student", "Faculty / Admin"])

# Initialize session storage
if "data" not in st.session_state:
    st.session_state.data = []

# =========================
# STUDENT VIEW
# =========================
if role == "Student":
    st.subheader("Submit Course Feedback")

    student = st.text_input("Student Name")
    faculty = st.text_input("Faculty Name")
    course = st.text_input("Course Name")
    feedback = st.text_area("Enter Your Feedback")

    if st.button("Submit Feedback"):
        if student and faculty and course and feedback:
            sentiment, stars, rating = analyze_feedback(feedback)

            st.session_state.data.append({
                "Student": student,
                "Faculty": faculty,
                "Course": course,
                "Feedback": feedback,
                "Sentiment": sentiment,
                "Stars": stars,
                "Rating": rating
            })

            st.success("Feedback submitted successfully!")

            # Optional: show analysis to student
            st.subheader("Your Feedback Analysis")
            st.write(f"**Sentiment:** {sentiment}")
            st.write(f"**Star Rating:** {stars}")
            st.write(f"**Speaking Rating:** {rating}")

        else:
            st.warning("Please fill all fields.")

# =========================
# FACULTY / ADMIN VIEW
# =========================
else:
    st.subheader("Feedback Analytics Dashboard")

    if len(st.session_state.data) == 0:
        st.info("No feedback available yet.")
    else:
        df = pd.DataFrame(st.session_state.data)

        st.subheader("Submitted Feedback")
        st.dataframe(df)

        # ----- Sentiment Analysis Graph -----
        st.subheader("Sentiment Distribution")

        sentiment_counts = df["Sentiment"].value_counts()

        fig, ax = plt.subplots()
        ax.bar(
            sentiment_counts.index,
            sentiment_counts.values,
            color=["green", "orange", "red"]
        )

        ax.set_xlabel("Sentiment Type")
        ax.set_ylabel("Number of Feedbacks")
        ax.set_title("Audience Feedback Sentiment Analysis")

        st.pyplot(fig)
