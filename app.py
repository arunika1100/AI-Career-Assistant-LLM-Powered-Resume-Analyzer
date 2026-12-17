import streamlit as st
import json

from ai_engine import extract_resume_text, analyze_resume

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(page_title="AI Career Assistant", page_icon="🚀", layout="wide")

st.title("🚀 AI Career Assistant")

st.write(
    "Analyze your resume, identify skill gaps and prepare "
    "for your target job using Generative AI."
)

st.divider()


# ---------------- INPUT SECTION ----------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")

    uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

with col2:
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description",
        height=200,
        placeholder="Paste the complete job description here...",
    )


# ---------------- ANALYSIS BUTTON ----------------

if st.button("🚀 Analyze My Resume", type="primary", use_container_width=True):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter the job description.")

    else:
        try:
            with st.spinner("Extracting resume text..."):
                resume_text = extract_resume_text(uploaded_file)

            with st.spinner("Gemini AI is analyzing your profile..."):
                analysis = analyze_resume(resume_text, job_description)

            if isinstance(analysis, str):
                cleaned_data = analysis.strip()

                if cleaned_data.startswith("```"):
                    cleaned_data = (
                        cleaned_data.replace("```json", "").replace("```", "").strip()
                    )

                analysis = json.loads(cleaned_data)

            if not isinstance(analysis, dict):
                raise ValueError("AI returned an unexpected response format.")

            st.session_state["analysis"] = analysis

            st.success("Resume analysis completed successfully!")

        except json.JSONDecodeError:
            st.error("AI returned invalid JSON. Please click Analyze again.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")


# ---------------- DISPLAY ANALYSIS ----------------

if "analysis" in st.session_state:

    data = st.session_state["analysis"]

    if not isinstance(data, dict):
        st.error("Invalid analysis data. Please analyze again.")
        st.stop()

    st.divider()
    st.header("📊 Your Career Analysis Dashboard")

    # ---------------- MATCH SCORE ----------------

    st.subheader("1. Overall Compatibility")

    score = int(data.get("match_score", 0))
    score = max(0, min(100, score))

    col1, col2 = st.columns([1, 2])

    with col1:
        st.metric("Resume Match Score", f"{score}%")

    with col2:
        st.progress(score / 100)
        st.write(data.get("match_explanation", "No explanation available."))

    st.divider()

    # ---------------- SKILLS ANALYSIS ----------------

    st.subheader("2. Skills Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### ✅ Matching Skills")

        matching = data.get("matching_skills", [])

        if matching:
            for skill in matching:
                st.success(skill)
        else:
            st.info("No matching skills identified.")

    with col2:
        st.markdown("#### ⚠️ Missing / Weak Skills")

        missing = data.get("missing_skills", [])

        if missing:
            for skill in missing:
                st.warning(skill)
        else:
            st.info("No major skill gaps identified.")

    st.divider()

    # ---------------- RESUME SUGGESTIONS ----------------

    st.subheader("3. Resume Improvement Suggestions")

    suggestions = data.get("resume_suggestions", [])

    if suggestions:
        for i, suggestion in enumerate(suggestions, 1):
            st.markdown(f"**{i}.** {suggestion}")
    else:
        st.info("No suggestions available.")

    st.divider()

    # ---------------- IMPROVED SUMMARY ----------------

    st.subheader("4. AI-Generated Professional Summary")

    summary = data.get("improved_summary", "")

    if summary:
        st.info(summary)
    else:
        st.info("No professional summary generated.")

    st.divider()

    # ---------------- INTERVIEW PREPARATION ----------------

    st.subheader("5. Interview Preparation")

    questions = data.get("interview_questions", [])

    if questions:

        for i, item in enumerate(questions, 1):

            if isinstance(item, dict):

                question = item.get("question", "Interview question")

                answer = item.get("sample_answer", "Sample answer not available.")

            else:
                question = str(item)
                answer = "Sample answer not available."

            with st.expander(f"Question {i}: {question}"):

                st.markdown("**Suggested Answer:**")
                st.write(answer)

    else:
        st.info("No interview questions generated.")

    st.divider()

    # ---------------- DOWNLOAD REPORT ----------------

    st.subheader("6. Download Your Analysis")

    report = json.dumps(data, indent=4, ensure_ascii=False)

    st.download_button(
        label="⬇️ Download Analysis Report",
        data=report,
        file_name="AI_Career_Analysis.json",
        mime="application/json",
        use_container_width=True,
    )

    st.divider()

    st.caption("Powered by Google Gemini | AI Career Assistant")
