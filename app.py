import streamlit as st 
from utils import (
    extract_text_from_pdf, 
    preprocess_text, 
    calculate_match,
    extract_skills,
    calculate_final_score
) 

st.set_page_config(
    page_title = "ResumeMatch AI",
    page_icon = "📄",
    layout = "wide"
)

st.title("📄 ResumeMatch AI")
st.caption("Smart Resume Screening & Job Match Analysis using NLP")
st.info(
    "Upload your resume (PDF) and paste a job description. The application analyzes resume relevance using NLP, TF-IDF, cosine similarity, and technical skill matching."
)

uploaded_resume = st.file_uploader(
    "Upload Resume (PDF)",
    type = ["pdf"]
)

job_description = st.text_area(
    "Paste the Job Description",
    height = 250
)

if st.button("Analyze Resume"):
    if uploaded_resume is not None and job_description.strip() != "":
        resume_text = extract_text_from_pdf(uploaded_resume)
        cleaned_resume = preprocess_text(resume_text) 
        cleaned_jd = preprocess_text(job_description)
        resume_skills = extract_skills(cleaned_resume)
        jd_skills = extract_skills(cleaned_jd)
        score, matched_keywords, missing_keywords = calculate_match(
            cleaned_resume,
            cleaned_jd
        )
        matched_skills = list(set(resume_skills).intersection(jd_skills))
        missing_skills = list(set(jd_skills) - set(resume_skills))
        
        final_score = calculate_final_score(
            score,
            matched_skills,
            len(jd_skills)
        )
        
        st.success(f"Final Resume Match Score: {final_score}%")
        
        st.subheader("💻 Technical Skills Analysis")
        col3, col4 = st.columns(2)
        with col3:
            st.markdown("### ✅ Matched Skills")
            if matched_skills:
                for skill in matched_skills:
                    st.write(f"- {skill}")
            else:
                st.write("No matching skills found")
            
        with col4:
            st.markdown("### ⚠️Missing Skills")
            if missing_skills:
                for skill in missing_skills:
                    st.write(f"-{skill}")
            else:
                st.write("No missing skills.")
        
    else:
        st.error("Please upload a resume and paste a jon description.")
        