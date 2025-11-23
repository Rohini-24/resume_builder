import streamlit as st
import requests

st.title("Resume Builder")

name = st.text_input("Name")
email = st.text_input("Email")
phone = st.text_input("Phone")
summary = st.text_area("Summary")
skills = st.text_area("Skills (comma separated)")
education = st.text_area("Education")
experience = st.text_area("Experience")
projects = st.text_area("Projects")

if st.button("Generate Resume"):
    payload = {
        "name": name,
        "email": email,
        "phone": phone,
        "summary": summary,
        "skills": skills,
        "education": education,
        "experience": experience,
        "projects": projects
    }

    with st.spinner("Generating resume..."):
        response = requests.post("http://127.0.0.1:8000/generate-resume", json=payload)

    if response.status_code == 200:
        st.success("Resume Generated Successfully!")

        pdf_bytes = response.content
        supabase_url = response.headers.get("supabase-url", "")

        st.download_button(
            label="📄 Download Resume PDF",
            data=pdf_bytes,
            file_name="resume.pdf",
            mime="application/pdf"
        )

        if supabase_url:
            st.markdown(
                f"### ☁️ Download from Supabase\n"
                f"[Click Here]({supabase_url})"
            )

    else:
        st.error("❌ Error generating resume")
