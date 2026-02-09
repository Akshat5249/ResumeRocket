# ResumeRocket 🚀 – ATS Scanner + GitHub Analyzer + AI Rewrite

ResumeRocket is a portfolio-ready Streamlit app that helps you:

- **Scan your resume like an ATS**, with a score and concrete fixes
- **Turn your GitHub into resume bullets**
- **Rewrite resume sections with AI**, with before/after scores

All in a single-page Streamlit UI, deployable to **Streamlit Cloud**.

---

## Features

- **ATS Score Scanner**
  - Upload **PDF/DOCX** or paste text
  - **ATS score** with color-coded progress bar
  - Issues + quick fixes (keywords, structure, readability, length)
  - Shareable analysis link (via SQLite)
  - Export resume text to **PDF**
  - Built-in **demo resume** for instant testing

- **GitHub Analyzer**
  - Enter GitHub username
  - Generates **resume-ready bullets** from public repos
  - Builds a simple **skills cloud** based on languages

- **AI Rewrite Assistant**
  - Select section (Experience, Summary, etc.)
  - Paste text → AI rewrite
  - Shows **ATS score improvement** (before/after)
  - Copy-to-clipboard via Streamlit’s code block copy button

- **Production niceties**
  - Modern gradient UI (Linear/Supabase style)
  - **Dark mode toggle**
  - File drag & drop via `st.file_uploader`
  - Session-based rate limiting (**5 free scans**)
  - SQLite-backed analysis storage (`resumerocket.db`)

---

## Tech Stack

- **Frontend / App**: [Streamlit](https://streamlit.io/)
- **PDF parsing**: [PyMuPDF (`fitz`)](https://pymupdf.readthedocs.io/)
- **DOCX parsing**: [python-docx](https://python-docx.readthedocs.io/)
- **GitHub API**: [PyGithub](https://pygithub.readthedocs.io/)
- **AI**: [OpenAI API](https://platform.openai.com/)
- **Storage**: SQLite (`resumerocket.db`)

---

## Local Setup

### 1. Clone and install

```bash
cd /path/to/your/projects
git clone <this-repo> resumerocket
cd resumerocket

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate

pip install -r requirements.txt
```

### 2. Configure environment

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` and set:

```bash
OPENAI_API_KEY=sk-...
GITHUB_TOKEN=ghp-...
```

- `OPENAI_API_KEY`: OpenAI API key (used for rewrites)
- `GITHUB_TOKEN`: GitHub personal access token (read-only scope is enough)

### 3. Run locally

```bash
streamlit run app.py
```

Open the printed URL (usually `http://localhost:8501`) in your browser.

---

## Streamlit Cloud Deployment

1. Push this project to GitHub (or your preferred Git host).
2. Go to **Streamlit Cloud** and create a new app:
   - **Repository**: your `resumerocket` repo
   - **Main file**: `app.py`
3. Set **Secrets / Environment**:
   - In Streamlit Cloud, open your app → **Settings → Secrets**.
   - Add:

     ```toml
     OPENAI_API_KEY="sk-..."
     GITHUB_TOKEN="ghp-..."
     ```

4. Deploy. Streamlit Cloud will automatically install dependencies from `requirements.txt`.

---

## How ATS Scoring Works

The `ats_score(resume_text)` function returns:

- `score`: integer 0–100
- `issues`: list of plain-language issues
- `quick_fixes`: concrete suggestions
- `breakdown`: internal scoring breakdown

Heuristic weights:

- **40% Keywords** – presence of: `Python`, `React`, `SQL`, `AWS`, `Docker`
- **30% Structure** – presence of sections: `Experience`, `Skills`, `Education`
- **20% Readability** – bullet usage and action verbs (`Built`, `Designed`, `Implemented`, etc.)
- **10% Length** – 1 page (~450–800 words) is ideal

This is intentionally simple but gives realistic, explainable feedback for portfolio/demo use.

---

## Screens / Tabs

- **Tab 1 – ATS Scanner**
  - Upload PDF/DOCX or paste text
  - Run scan → ATS score, issues, quick fixes, breakdown
  - Share analysis via `?share_id=<uuid>`
  - Export current text to PDF

- **Tab 2 – GitHub Analyzer**
  - Input GitHub username
  - Generates bullets like:

    ```text
    - Built `ecommerce-api` (Python) – 120 commits, 15★ ⭐⭐ – Production-grade project
    ```

  - Shows simple skills cloud

- **Tab 3 – AI Rewrite**
  - Select section (Experience / Summary / Projects / Skills / Education)
  - Paste original text
  - AI rewrite + estimated ATS score improvement (before/after)

---

## Environment & Secrets

Local development uses **`.env`** via `python-dotenv`. In production (Streamlit Cloud), use **Secrets** instead; environment variables will be read by the same keys:

- `OPENAI_API_KEY`
- `GITHUB_TOKEN`

The app will show a clear error message if keys are not configured.

---

## Notes & Limitations

- ATS scoring is **heuristic** and intentionally simple; do not treat it as an exact replica of real ATS systems.
- GitHub bullets use public repo metadata (commits, stars, language) and may take a few seconds for users with many repos.
- Rate limiting (`5` scans) is **per Streamlit session** (not global) and stored in `st.session_state`.

---

## Screenshots (suggested for your repo)

Add screenshots like:

- `screenshots/01-ats-scanner.png`
- `screenshots/02-github-analyzer.png`
- `screenshots/03-ai-rewrite.png`

And reference them in the README once captured.

