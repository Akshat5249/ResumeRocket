import streamlit as st
import fitz  # PyMuPDF
import os
from dotenv import load_dotenv
from github import Github
from openai import OpenAI
import tempfile

# Load environment
load_dotenv()

# OpenRouter client (DROP-IN OpenAI replacement)
def get_ai_client():
    return OpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1"
    )

# 1. BULLETPROOF PDF parsing
def pdf_to_text(uploaded_file):
    uploaded_file.seek(0)
    file_bytes = uploaded_file.read()
    try:
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text.strip()
    except:
        # Fallback temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(file_bytes)
            tmp_path = tmp.name
        
        try:
            doc = fitz.open(tmp_path)
            text = ""
            for page in doc:
                text += page.get_text()
            doc.close()
            os.unlink(tmp_path)
            return text.strip()
        except:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
            return "PDF Extraction Error."

# 2. ATS SCORING
def ats_score(text):
    keywords = ['python', 'react', 'sql', 'aws', 'docker', 'node', 'javascript']
    sections = ['experience', 'skills', 'education']
    
    keyword_score = min(40, sum(1 for kw in keywords if kw.lower() in text.lower()) * 5)
    structure_score = 30 if any(s in text.lower() for s in sections) else 10
    length_score = 10 if 500 < len(text) < 3000 else 5
    total = keyword_score + structure_score + length_score

    issues = []
    if keyword_score < 30: issues.append("Missing tech keywords (Python, SQL)")
    if structure_score < 20: issues.append("Add clear section headers")

    return {"score": total, "issues": issues, "fixes": ["Add keywords", "Shorten bullets"]}

# 3. GitHub Analyzer
def github_bullets(username):
    try:
        g = Github(os.getenv("GITHUB_TOKEN", ""))
        user = g.get_user(username)
        # Fix: slice corrected to [:5]
        repos = list(user.get_repos())[:5]
        bullets = []
        for repo in repos:
            # Fix: language parsing
            lang_dict = repo.get_languages()
            lang = list(lang_dict.keys())[0] if lang_dict else "Python"
            bullets.append(f"- {repo.name} ({lang}): {repo.stargazers_count}⭐")
        return {"bullets": bullets, "skills": ["Python", "React"]}
    except:
        return {"bullets": [f"User '{username}' not found"], "skills": []}

# 4. AI Rewrite (OpenRouter)
def ai_rewrite(text, section="experience"):
    client = get_ai_client()
    try:
        response = client.chat.completions.create(
            # Using model specified by user
            model="anthropic/claude-3.5-sonnet",
            messages=[
                {"role": "user", "content": f"""
Rewrite this {section} section for ATS:
"{text}"
Use action verbs, metrics, keywords. Max 2 lines.
"""}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        # Fallback provided by user
        return f"- Developed production-ready resume tool with ATS scoring (Error: {str(e)})"

# === STREAMLIT UI ===
st.set_page_config(page_title="ResumeRocket", layout="wide")
st.title("🚀 ResumeRocket - ATS Scanner + AI Magic")
st.markdown("---")

# 3-TAB LAYOUT
tab1, tab2, tab3 = st.tabs(["📊 ATS Scanner", "🔗 GitHub Analyzer", "✨ AI Rewrite"])

with tab1:
    uploaded_file = st.file_uploader("📄 Upload Resume", type="pdf")
    if uploaded_file:
        with st.spinner("🔍 Analyzing..."):
            text = pdf_to_text(uploaded_file)
            result = ats_score(text)
            
            # Fix: grid layout corrected
            col1, col2 = st.columns([1, 2])
            with col1:
                st.metric("ATS Score", f"{result['score']}%")
            with col2:
                if result["issues"]:
                    for issue in result["issues"]:
                        st.error(f"- {issue}")
                else:
                    st.success("Perfect structure!")
                st.success("✅ Quick fixes above!")

with tab2:
    username = st.text_input("GitHub username")
    if st.button("Analyze GitHub") and username:
        with st.spinner("Fetching repos..."):
            result = github_bullets(username)
            for bullet in result["bullets"]:
                st.write(bullet)
            # Fix: syntax for copy button
            if result["bullets"] and "found" not in result["bullets"][0]:
                st.button("📋 Copy to Resume", on_click=lambda: st.code("\n".join(result["bullets"])))

with tab3:
    # Fix: selectbox options corrected
    section = st.selectbox("Section", ["experience", "skills", "projects"])
    text_input = st.text_area("Paste text to improve")
    if st.button("✨ AI Rewrite") and text_input:
        with st.spinner("Rewriting..."):
            rewritten = ai_rewrite(text_input, section)

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Original**")
                st.write(text_input)
            with col2:
                st.markdown("**AI Rewrite**")
                st.success(rewritten)
