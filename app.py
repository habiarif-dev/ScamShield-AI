import html
import io

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from agents.orchestrator import scan_message


# ==================================================
# THEME (styles and small UI helpers)
# ==================================================

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@500;700;800&family=Figtree:wght@400;500;600;700&family=Instrument+Serif:ital@1&display=swap');
@property --p { syntax: '<number>'; inherits: false; initial-value: 0; }

:root {
  --bg: #060a16; --card: rgba(255,255,255,.05); --line: rgba(255,255,255,.10);
  --cyan: #22d3ee; --indigo: #6366f1;
  --ok: #34d399; --warn: #fbbf24; --bad: #f87171;
  --text: #e6edf7; --muted: #8fa3bf;
}

/* background: colour glows plus a faint grid that fades toward the edges */
.stApp {
  color: var(--text); font-family: 'Figtree', sans-serif;
  background:
    radial-gradient(60% 45% at 88% 0%, rgba(34,211,238,.20), transparent 60%),
    radial-gradient(55% 45% at 0% 100%, rgba(99,102,241,.26), transparent 60%),
    var(--bg);
}
.stApp::before {
  content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background-image:
    linear-gradient(rgba(255,255,255,.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.04) 1px, transparent 1px);
  background-size: 42px 42px;
  -webkit-mask-image: radial-gradient(ellipse at center, #000 25%, transparent 75%);
  mask-image: radial-gradient(ellipse at center, #000 25%, transparent 75%);
}
[data-testid="stAppViewContainer"] { position: relative; z-index: 1; }
[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }
.block-container { max-width: 1050px; padding: 1.8rem 2rem 2rem; }

h1, h2, h3 { color: #f1f5f9 !important; font-family: 'Sora', sans-serif !important; font-weight: 700 !important; letter-spacing: -.01em; }
h2 { font-size: 1.45rem !important; }
p, label, li { color: #cbd5e1; font-family: 'Figtree', sans-serif; line-height: 1.65; }
.stCaption, [data-testid="stCaptionContainer"] { color: var(--muted); }
hr { border-color: var(--line) !important; }

section[data-testid="stSidebar"] {
  background: rgba(8,14,32,.72); backdrop-filter: blur(16px); border-right: 1px solid var(--line);
}
/* fixed width while open; collapsing and the mobile drawer keep working */
section[data-testid="stSidebar"][aria-expanded="true"] { width: clamp(270px, 24vw, 340px) !important; min-width: clamp(270px, 24vw, 340px) !important; max-width: clamp(270px, 24vw, 340px) !important; }
[data-testid="stSidebarHeader"] { height: 2.6rem !important; min-height: 0 !important; padding: .6rem 1rem 0 !important; }
[data-testid="stSidebarUserContent"] { padding: .4rem 1.1rem 3rem !important; }
/* scrolling: slim cyan scrollbar, extra bottom room so the last item is never cut off */
[data-testid="stSidebarContent"] { max-height: 100vh; max-height: 100dvh; overscroll-behavior: contain; -webkit-overflow-scrolling: touch; overflow-y: auto; overflow-x: hidden; scrollbar-width: thin; scrollbar-color: rgba(34,211,238,.4) transparent; }
[data-testid="stSidebarContent"]::-webkit-scrollbar { width: 6px; }
[data-testid="stSidebarContent"]::-webkit-scrollbar-thumb { background: rgba(34,211,238,.4); border-radius: 6px; }
section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: .6rem; }
section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3 { font-size: 16px !important; line-height: 1.35; padding: .2rem 0 .6rem !important; margin: 0 !important; }
section[data-testid="stSidebar"] h2 { font-size: 19px !important; padding-bottom: .3rem !important; }
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { font-size: .88rem; line-height: 1.5; padding-bottom: .3rem; }
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { padding-top: .2rem; }
section[data-testid="stSidebar"] hr { margin: 1rem 0; }
section[data-testid="stSidebar"] .chips { gap: 7px; padding-bottom: .3rem; }
section[data-testid="stSidebar"] .chip { font-size: .8rem; padding: 5px 11px; }

/* inputs */
/* message field */
[data-baseweb="textarea"], [data-baseweb="textarea"] [data-baseweb="base-input"], .stTextArea textarea { background: #0F1B2D !important; }
[data-baseweb="textarea"] {
  border: 1px solid rgba(31,182,217,.4) !important; border-radius: 14px !important;
  transition: border-color .15s, box-shadow .15s;
}
[data-baseweb="textarea"]:focus-within { border-color: #22D3EE !important; box-shadow: 0 0 0 3px rgba(34,211,238,.18) !important; }
.stTextArea textarea {
  color: #E6EDF5 !important; caret-color: #22D3EE; border-radius: 14px !important;
  font-family: 'Figtree', sans-serif !important; font-size: 15px !important; line-height: 1.7 !important;
}
.stTextArea textarea::placeholder { color: #8FA3BA !important; opacity: 1 !important; }
[data-testid="stFileUploaderDropzone"], [data-testid="stFileUploader"] section {
  background: rgba(34,211,238,.05) !important; border: 1.5px dashed rgba(34,211,238,.45) !important; border-radius: 16px !important;
}
[data-testid="stAlert"] { border-radius: 14px; backdrop-filter: blur(10px); }
[data-testid="stExpander"] { background: var(--card); border: 1px solid var(--line); border-radius: 14px; }

/* buttons: Analyze = gradient, Clear = quiet outline */
.stButton > button {
  background: linear-gradient(135deg, var(--cyan), var(--indigo)); border: 0; border-radius: 12px;
  min-height: 46px; font-weight: 700; transition: transform .15s, box-shadow .15s;
}
.stButton > button p { color: #04101c; font-weight: 700; }
.stButton > button:hover { transform: translateY(-2px); box-shadow: 0 8px 28px rgba(34,211,238,.35); }
.stButton > button[kind="secondary"], .stButton > [data-testid="stBaseButton-secondary"] {
  background: transparent; border: 1px solid var(--line);
}
.stButton > button[kind="secondary"] p, .stButton > [data-testid="stBaseButton-secondary"] p { color: var(--text); }

/* components */
.glass {
  background: var(--card); backdrop-filter: blur(14px); border: 1px solid var(--line);
  border-radius: 22px; box-shadow: 0 10px 40px rgba(0,0,0,.35);
}
.hero { display: flex; align-items: center; gap: 22px; padding: 24px 28px; margin-bottom: 1.4rem; }
.shield { position: relative; width: 84px; height: 84px; flex: none; display: grid; place-items: center; font-size: 38px; }
.shield span { filter: drop-shadow(0 0 14px rgba(34,211,238,.85)); }
.shield::before, .shield::after {
  content: ""; position: absolute; inset: 0; border-radius: 50%;
  border: 1.5px solid rgba(34,211,238,.55); animation: ping 2.8s ease-out infinite;
}
.shield::after { animation-delay: 1.4s; }
@keyframes ping { from { transform: scale(.7); opacity: .9; } to { transform: scale(1.5); opacity: 0; } }
.brand { font-family: 'Sora', sans-serif; font-weight: 800; font-size: 2.3rem; line-height: 1.1; letter-spacing: -.02em; color: #f1f5f9; }
.brand b { color: var(--cyan); }
.brand i { font-family: 'Instrument Serif', serif; font-weight: 400; margin-left: .15em; color: #dbeafe; }
.tag { color: var(--muted); margin: .35rem 0 0; }

.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chip { padding: 6px 13px; border-radius: 999px; font-size: .86rem; background: rgba(255,255,255,.06); border: 1px solid var(--line); }

.legend { display: flex; flex-direction: column; gap: 10px; padding-bottom: .3rem; }
.legend div { display: flex; align-items: baseline; gap: 10px; font-size: .88rem; line-height: 1.4; }
.legend i { width: 10px; height: 10px; border-radius: 50%; flex: none; background: var(--c); box-shadow: 0 0 10px var(--c); }
.legend span { color: #cbd5e1; }
.legend b { color: #f1f5f9; }

.result { display: flex; gap: 28px; align-items: center; padding: 24px 28px; margin: 1rem 0; border-left: 4px solid var(--c); }
.gauge {
  width: 132px; height: 132px; flex: none; border-radius: 50%; display: grid; place-items: center;
  background: conic-gradient(var(--c) calc(var(--p) * 1%), rgba(255,255,255,.08) 0); animation: fill 1.2s ease-out;
}
.gauge div { width: 102px; height: 102px; border-radius: 50%; background: #0a1224; display: flex; flex-direction: column; align-items: center; justify-content: center; }
.gauge .n { font: 700 1.9rem/1 'Sora', sans-serif; }
.gauge .of { font-size: .68rem; color: var(--muted); margin-top: 3px; }
@keyframes fill { from { --p: 0; } }
.result h3 { margin: 0; padding: 0; color: var(--c) !important; }

.item {
  background: var(--card); border: 1px solid var(--line); border-left: 3px solid var(--c);
  border-radius: 12px; padding: 12px 16px; margin-bottom: 9px; font-size: .93rem; overflow-wrap: anywhere;
}
.footer { text-align: center; color: #64748b; font-size: .8rem; line-height: 1.9; padding: 14px 0; }
.footer em { font-family: 'Instrument Serif', serif; font-size: 1.15rem; color: var(--muted); }

@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
@media (max-width: 768px) {
  .block-container { padding: 1.2rem 1rem 1.5rem; }
  section[data-testid="stSidebar"][aria-expanded="true"] { width: min(320px, 85vw) !important; min-width: min(320px, 85vw) !important; max-width: min(320px, 85vw) !important; }
}
@media (max-width: 640px) {
  div[data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: .6rem !important; }
  div[data-testid="column"], div[data-testid="stColumn"] { min-width: 100% !important; flex: 1 1 100% !important; }
  .hero, .result { flex-direction: column; text-align: center; }
  .brand { font-size: 1.8rem; }
  h2 { font-size: 1.2rem !important; }
}
@media (max-width: 640px) { .stTextArea textarea { font-size: 16px !important; } }
@media (max-width: 380px) {
  .block-container { padding: 1rem .7rem 1.2rem; }
  .hero { padding: 18px; gap: 14px; }
  .brand { font-size: 1.5rem; }
  .gauge { width: 112px; height: 112px; }
  .gauge div { width: 86px; height: 86px; }
}
</style>
"""


def apply_theme():
    """Inject the global theme. Call once, right after st.set_page_config."""
    st.markdown(_CSS, unsafe_allow_html=True)


def hero(tagline="Check any message, link or file before you reply, pay or click."):
    st.markdown(
        '<div class="glass hero"><div class="shield"><span>🛡️</span></div><div>'
        '<div class="brand">SCAM<b>SHIELD</b><i>AI</i></div>'
        f'<p class="tag">{html.escape(tagline)}</p></div></div>',
        unsafe_allow_html=True,
    )


def capability_pills(items):
    pills = "".join(f'<span class="chip">{html.escape(i)}</span>' for i in items)
    st.markdown(f'<div class="chips">{pills}</div>', unsafe_allow_html=True)


def risk_card(score, level, message):
    """score: 0-100 screening score. level: 'High', 'Medium' or 'Low'."""
    score = max(0, min(100, round(float(score))))
    colour = {"High": "var(--bad)", "Medium": "var(--warn)"}.get(level, "var(--ok)")
    st.markdown(
        f'<div class="glass result" style="--c:{colour}">'
        f'<div class="gauge" style="--p:{score}"><div><span class="n">{score}</span>'
        '<span class="of">out of 100</span></div></div>'
        f'<div><h3>{html.escape(str(level))} risk</h3>'
        f'<p class="tag">{html.escape(message)}</p></div></div>',
        unsafe_allow_html=True,
    )


def item(text, icon="⚠️", kind="warn"):
    colour = "var(--warn)" if kind == "warn" else "var(--ok)"
    st.markdown(
        f'<div class="item" style="--c:{colour}">{icon}&nbsp; {html.escape(str(text))}</div>',
        unsafe_allow_html=True,
    )


def footer():
    st.markdown(
        '<div class="footer"><em>Think before you trust</em><br>'
        'Built for the PakAngels Gen Agentic AI Hackathon</div>',
        unsafe_allow_html=True,
    )


def risk_legend():
    rows = (
        ("High", "serious warning signs", "var(--bad)"),
        ("Medium", "verify before acting", "var(--warn)"),
        ("Low", "no major indicators found", "var(--ok)"),
    )
    html_rows = "".join(
        f'<div style="--c:{c}"><i></i><span><b>{n}</b> {html.escape(t)}</span></div>'
        for n, t, c in rows
    )
    st.markdown(f'<div class="legend">{html_rows}</div>', unsafe_allow_html=True)


# ==================================================
# PAGE CONFIGURATION AND THEME
# ==================================================

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="auto"
)

apply_theme()


# ==================================================
# FILE TEXT EXTRACTION
# ==================================================

def extract_file_text(uploaded_file):

    file_name = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    if len(file_bytes) > 10 * 1024 * 1024:
        raise ValueError("File size must be 10 MB or less.")

    if file_name.endswith(".txt"):

        return file_bytes.decode("utf-8-sig", errors="replace")

    elif file_name.endswith(".csv"):

        dataframe = pd.read_csv(io.BytesIO(file_bytes))
        return dataframe.to_string(index=False)

    elif file_name.endswith(".pdf"):

        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(file_bytes))

        extracted_text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found in this PDF. "
                "Scanned PDFs may require OCR."
            )

        return extracted_text

    elif file_name.endswith(".docx"):

        from docx import Document

        document = Document(io.BytesIO(file_bytes))

        extracted_text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found in this DOCX file."
            )

        return extracted_text

    else:

        raise ValueError("This file format is not supported.")


# ==================================================
# ANALYSIS FUNCTION
# ==================================================

def analyze_content(content, source_name, use_gemini):

    if not content.strip():
        st.warning("No readable text was found.")
        return

    if len(content.strip()) < 10:
        st.warning("Please provide at least 10 characters for analysis.")
        return

    try:

        with st.spinner("Scanning content and preparing analysis..."):

            result = scan_message(
                content,
                use_gemini=use_gemini
            )

        st.session_state["scan_result"] = result
        st.session_state["last_message"] = content
        st.session_state["source_name"] = source_name

        st.session_state["scroll_to_results"] = True

    except Exception as error:

        st.error("Unable to analyze the content.")
        st.exception(error)


# ==================================================
# CLEAR FUNCTION
# ==================================================

def clear_analysis():

    st.session_state.pop("scan_result", None)
    st.session_state.pop("last_message", None)
    st.session_state.pop("source_name", None)
    st.session_state.pop("scroll_to_results", None)

    st.session_state["message_input"] = ""
    st.session_state["uploaded_file"] = None
    st.session_state["gemini_opt_in"] = False


# ==================================================
# HEADER
# ==================================================

hero()


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🛡️ ScamShield AI")
    st.caption("Digital safety assistant")

    st.divider()

    st.markdown("### 🔍 Detection capabilities")

    capability_pills([
        "💼 Fake job offers",
        "🎓 Scholarship scams",
        "🔐 OTP phishing",
        "📈 Investment fraud",
        "🎁 Fake prizes",
        "🛒 Suspicious online stores",
        "🔗 Suspicious links",
        "📱 Remote access scams"
    ])

    st.divider()

    st.markdown("### 📊 Risk classification")
    risk_legend()

    st.divider()

    st.caption("PakAngels Gen Agentic AI Hackathon")


# ==================================================
# MESSAGE INPUT
# ==================================================

st.markdown("## ✉️ Analyze a message")

st.write(
    "Paste a suspicious WhatsApp message, SMS, email, "
    "job offer, scholarship announcement or investment claim."
)

message = st.text_area(
    "Message content",
    placeholder=(
        "Example: Congratulations! You have won Rs. 500,000. "
        "Pay a registration fee immediately to claim your prize."
    ),
    height=150,
    max_chars=10000,
    key="message_input"
)


# ==================================================
# FILE UPLOAD
# ==================================================

st.markdown("**📎 Or upload a file for analysis**")

uploaded_file = st.file_uploader(
    "Upload PDF, TXT, DOCX or CSV",
    type=["pdf", "txt", "docx", "csv"],
    help="Maximum file size: 10 MB. Only readable text is analyzed.",
    label_visibility="collapsed",
    key="uploaded_file"
)

if uploaded_file:
    st.caption(f"📄 Selected file: {uploaded_file.name}")


# ==================================================
# GEMINI CONSENT
# ==================================================

use_gemini = st.checkbox(
    "Enable Gemini AI contextual analysis",
    value=False,
    key="gemini_opt_in",
    help=(
        "When enabled, the message text or extracted file text "
        "will be sent to Google's Gemini API for additional analysis."
    )
)

st.caption(
    "Privacy notice: Gemini analysis sends the submitted message "
    "or extracted file text to Google's API. Do not submit passwords, "
    "OTPs, PINs or other sensitive personal information. "
    "If this option is unchecked, only the local hybrid detector runs."
)


# ==================================================
# ACTION BUTTONS
# ==================================================

scan_col, clear_col = st.columns([3, 1])

with scan_col:

    scan_clicked = st.button(
        "🔍  Analyze Message",
        type="primary",
        use_container_width=True
    )

with clear_col:

    st.button(
        "✕  Clear",
        use_container_width=True,
        on_click=clear_analysis
    )


# ==================================================
# PROCESS ANALYSIS
# ==================================================

if scan_clicked:

    if uploaded_file:

        try:

            extracted_text = extract_file_text(uploaded_file)

            analyze_content(
                extracted_text,
                uploaded_file.name,
                use_gemini
            )

        except Exception as error:

            st.error(f"Unable to read this file: {error}")

    elif message.strip():

        analyze_content(
            message,
            "Typed message",
            use_gemini
        )

    else:

        st.warning("Please enter a message or upload a file.")


# ==================================================
# ANALYSIS RESULTS
# ==================================================

RISK_MESSAGES = {
    "High": (
        "Serious warning signs detected. "
        "Avoid following suspicious instructions."
    ),
    "Medium": (
        "Potential warning signs detected. "
        "Verify the sender before taking action."
    ),
    "Low": (
        "No major warning signs detected. "
        "This does not guarantee that the message is safe."
    ),
}

if "scan_result" in st.session_state:

    st.markdown(
        '<div id="analysis-results"></div>',
        unsafe_allow_html=True
    )

    if st.session_state.pop("scroll_to_results", False):

        components.html(
            """
            <script>
                const parentWindow = window.parent;

                setTimeout(() => {
                    const target = parentWindow.document.getElementById(
                        "analysis-results"
                    );

                    if (target) {
                        target.scrollIntoView({
                            behavior: "smooth",
                            block: "start"
                        });
                    }
                }, 300);
            </script>
            """,
            height=0
        )

    result = st.session_state["scan_result"]

    risk = result["risk"]
    flags = result["flags"]
    advice = result["advice"]

    score = risk["score"]
    level = risk["level"]

    score_value = max(0, min(100, float(score)))

    st.divider()

    st.markdown("## 📋 Analysis report")

    source_name = st.session_state.get(
        "source_name",
        "Message"
    )

    st.caption(f"Analyzed source: {source_name}")

    # Risk summary

    risk_card(
        score_value,
        level,
        RISK_MESSAGES.get(level, RISK_MESSAGES["Low"])
    )

    st.caption(
        "The score is a rule-based screening indicator, not a calibrated "
        "probability of fraud. 0 means no detected risk indicators and "
        "100 is the maximum score."
    )

    # Warning signs

    st.markdown("### 🚩 Detected warning signs")

    if flags:

        st.caption(f"{len(flags)} indicator(s) detected")

        for index, flag in enumerate(flags, start=1):

            item(f'{index}. {flag["category"]}')

    else:

        st.info(
            "No warning signs from the current detection rules were found."
        )

    # Recommended actions

    st.markdown("### 🛡️ Recommended safety actions")

    for advice_item in advice:

        item(advice_item, icon="✓", kind="ok")

    # Gemini analysis

    st.markdown("### 🤖 Gemini AI contextual analysis")

    ai_status = result.get("ai_status", "Not requested")
    ai_analysis = result.get("ai_analysis", "")

    if ai_status == "Available":

        st.success("Gemini analysis completed")

        # st.write safely displays the returned text.
        st.write(ai_analysis)

    elif ai_status == "Unavailable":

        st.warning("Gemini analysis is currently unavailable.")

        st.caption(ai_analysis)

    else:

        st.info(
            "Gemini analysis was not enabled. "
            "The report uses the hybrid detection engine."
        )

    # Original content preview

    with st.expander("View analyzed content"):

        st.write(
            st.session_state["last_message"]
        )

    # Disclaimer

    st.divider()

    st.caption(
        result.get(
            "disclaimer",
            "Automated preliminary screening, not proof of fraud "
            "or legitimacy. Verify through official channels."
        )
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

footer()
