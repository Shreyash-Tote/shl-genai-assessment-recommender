import streamlit as st
import sys
import os

# Allow importing from rag folder
sys.path.append(os.path.join(os.path.dirname(__file__), "rag"))

from recommender import recommend

st.set_page_config(
    page_title="SHL GenAI Assessment Recommender",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 SHL GenAI Assessment Recommendation Engine")
st.write(
    "Enter a job description below and get recommended assessments "
    "along with clear explanations."
)

job_description = st.text_area(
    "Job Description",
    height=200,
    placeholder="Example: We are hiring a backend developer with strong Java skills..."
)
if job_description.strip().startswith("http"):
    st.info(
        "You entered a job link. Please paste the job description text. "
        "Job links can be converted to text before analysis."
    )


if st.button("Get Recommendations"):
    if not job_description.strip():
        st.warning("Please enter a job description.")
    else:
        with st.spinner("Analyzing job description..."):
            results = recommend(job_description)

        st.subheader("Recommended Assessments")

        for r in results:
            st.markdown(f"### {r['assessment_name']}")
            st.write(f"**Test Type:** {r['test_type']}")
            st.write(f"**Skills:** {', '.join(r['skills'])}")
            st.write(f"**Why this assessment:** {r['reason']}")
            st.markdown("---")
