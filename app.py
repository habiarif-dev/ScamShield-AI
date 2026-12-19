
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import io

from agents.orchestrator import scan_message


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# DESIGN SYSTEM
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@1,500;1,600&display=swap');

:root {
    --bg: #0b1220;
    --panel: #142238;
    --panel-light: #192b43;
    --border: #293c55;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'Manrope', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding: 1.8rem 2rem 2rem;
}

h1, h2, h3 {
    color: #f1f5f9 !important;
    font-family: 'Manrope', sans-serif !important;
    font-weight: 800 !important;
    letter-spacing: -0.7px;
}

h2 {
    font-size: 1.45rem !important;
}

p, label, li {
    color: #cbd5e1;
    font-family: 'Manrope', sans-serif;
    line-height: 1.65;
}

.stCaption {
    color: var(--muted);
}

section[data-testid="stSidebar"] {
    background: #101b2d;
    border-right: 1px solid var(--border);
}

section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    font-size: 17px !important;
}

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(28px, 4vw, 36px);
    font-weight: 800;
    letter-spacing: -1.6px;
    color: #f1f5f9;
}

.brand span {
    color: var(--accent);
}

.brand em {
    font-family: 'Playfair Display', Georgia, serif;
    font-weight: 600;
    font-style: italic;
    color: #dbeafe;
    letter-spacing: -1px;
}

.subtitle {
    color: var(--muted);
    font-family: 'Manrope', sans-serif;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1.5px;
    margin-top: 7px;
    margin-bottom: 25px;
}

.dashboard-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 19px;
    min-height: 110px;
}

.card-label {
    font-size: 11px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700;
}

.card-value {
    font-size: 23px;
    font-weight: 800;
    color: #f1f5f9;
    margin-top: 9px;
}

.card-icon {
    font-size: 21px;
    margin-bottom: 9px;
}

.analysis-item,
.advice-item {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 13px 15px;
    margin-bottom: 9px;
    color: var(--text);
    font-size: 13px;
    font-family: 'Manrope', sans-serif;
}

.stTextArea textarea {
    background: #111d30 !important;
    color: #f1f5f9 !important;
    border: 1px solid #34445b !important;
    border-radius: 11px !important;
    font-family: 'Manrope', sans-serif !important;
    font-size: 14px !important;
    line-height: 1.7 !important;
    padding: 14px !important;
}

.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 1px var(--accent) !important;
}

.stTextArea textarea::placeholder {
    color: #718096 !important;
}

[data-testid="stFileUploader"] {
    background: #111d30;
    border: 1px dashed #40546d;
    border-radius: 10px;
    padding: 8px;
}

[data-testid="stFileUploader"] section {
    padding: 8px;
}

.stButton button {
    background: #1685b5;
    color: white;
    border: 1px solid #1685b5;
    border-radius: 9px;
    min-height: 44px;
    font-family: 'Manrope', sans-serif;
    font-size: 13px;
    font-weight: 800;
    transition: all 0.2s ease;
}

.stButton button:hover {
    background: #11749f;
    color: white;
    border-color: #11749f;
}

[data-testid="stMetric"] {
    background: var(--panel);
    border: 1px solid var(--border);
    padding: 16px;
    border-radius: 11px;
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-family: 'Manrope', sans-serif !important;
}

[data-testid="stMetricValue"] {
    color: #f1f5f9 !important;
    font-family: 'Manrope', sans-serif !important;
}

[data-testid="stProgressBar"] {
    background: #263c55;
    border-radius: 20px;
    height: 13px;
}

[data-testid="stProgressBar"] > div > div {
    background: var(--accent);
    border-radius: 20px;
}

[data-testid="stExpander"] {
    background: #111d30;
    border: 1px solid var(--border);
    border-radius: 10px;
}

hr {
    border-color: #26364b !important;
}

.footer {
    text-align: center;
    color: #64748b;
    font-family: 'Manrope', sans-serif;
    font-size: 11px;
    letter-spacing: 0.7px;
    padding-top: 18px;
}

.footer em {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 15px;
    color: #94a3b8;
}

/* Tablet responsiveness */

@media screen and (max-width: 768px) {

    .block-container {
        padding: 1.2rem 1rem 1.5rem;
    }

    .brand {
        font-size: 29px;
        letter-spacing: -1px;
    }

    .subtitle {
        font-size: 10px;
        letter-spacing: 0.9px;
    }

    h2 {
        font-size: 1.3rem !important;
    }

    .dashboard-card {
        padding: 13px;
        min-height: 95px;
    }

    .card-value {
        font-size: 18px;
    }

    .card-label {
        font-size: 10px;
    }

    .stTextArea textarea {
        font-size: 14px !important;
    }

    [data-testid="stMetric"] {
        padding: 12px;
    }

    [data-testid="stMetricValue"] {
        font-size: 21px !important;
    }

    .stButton button {
        min-height: 44px;
        font-size: 13px;
    }

    .analysis-item,
    .advice-item {
        font-size: 13px;
        padding: 12px;
    }
}

/* Mobile responsiveness */

@media screen and (max-width: 640px) {

    .block-container {
        padding: 1rem 0.8rem 1.5rem;
        max-width: 100%;
    }

    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        gap: 0.6rem !important;
    }

    div[data-testid="column"] {
        min-width: 100% !important;
        width: 100% !important;
        flex: 1 1 100% !important;
    }

    .brand {
        font-size: 26px;
        letter-spacing: -0.9px;
    }

    .subtitle {
        font-size: 9px;
        letter-spacing: 0.7px;
        line-height: 1.7;
        margin-bottom: 18px;
    }

    h2 {
        font-size: 1.2rem !important;
    }

    h3 {
        font-size: 1rem !important;
    }

    .stTextArea textarea {
        font-size: 14px !important;
        min-height: 130px;
    }

    [data-testid="stFileUploader"] {
        padding: 6px;
    }

    [data-testid="stMetric"] {
        padding: 13px;
    }

    [data-testid="stMetricValue"] {
        font-size: 22px !important;
    }

    .stButton button {
        width: 100%;
        min-height: 46px;
        font-size: 13px;
    }

    .dashboard-card {
        padding: 13px;
        min-height: auto;
    }

    .card-value {
        font-size: 17px;
    }

    .analysis-item,
    .advice-item {
        padding: 12px;
        font-size: 12px;
        line-height: 1.7;
        overflow-wrap: anywhere;
    }

    [data-testid="stProgressBar"] {
        height: 12px;
    }

    .footer {
        font-size: 10px;
        line-height: 1.8;
        padding: 15px 5px;
    }
}

/* Small phones */

@media screen and (max-width: 380px) {

    .block-container {
        padding-left: 0.65rem;
        padding-right: 0.65rem;
    }

    .brand {
        font-size: 23px;
    }

    .subtitle {
        font-size: 8px;
        letter-spacing: 0.5px;
    }

    [data-testid="stMetricValue"] {
        font-size: 19px !important;
    }
}

</style>
""", unsafe_allow_html=True)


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

st.markdown(
    """
    <div class="brand">
        🛡️ SCAM<span>SHIELD</span> <em>AI</em>
    </div>

    <div class="subtitle">
        INTELLIGENT MESSAGE SCREENING
        &nbsp; · &nbsp;
        DIGITAL SAFETY PLATFORM
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🛡️ ScamShield AI")
    st.caption("DIGITAL SAFETY ASSISTANT")

    st.divider()

    st.markdown("### 🔍 Detection capabilities")

    detection_items = [
        "💼 Fake job offers",
        "🎓 Scholarship scams",
        "🔐 OTP phishing",
        "📈 Investment fraud",
        "🎁 Fake prizes",
        "🛒 Suspicious online stores",
        "🔗 Suspicious links",
        "📱 Remote access scams"
    ]

    for item in detection_items:
        st.markdown(f"- {item}")

    st.divider()

    st.markdown("### 📊 Risk classification")
    st.markdown("**High** — Serious warning signs")
    st.markdown("**Medium** — Verify before acting")
    st.markdown("**Low** — No major indicators found")

    st.divider()

    st.caption("PakAngels Gen Agentic AI Hackathon")


# ==================================================
# MESSAGE INPUT
# ==================================================

st.divider()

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

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "🚦 Risk classification",
            level
        )

    with col2:

        st.metric(
            "📊 Risk score",
            f"{score} / 100"
        )

    # Risk status

    if level == "High":

        st.error(
            "High risk: Serious warning signs detected. "
            "Avoid following suspicious instructions."
        )

    elif level == "Medium":

        st.warning(
            "Medium risk: Potential warning signs detected. "
            "Verify the sender before taking action."
        )

    else:

        st.info(
            "Low risk: No major warning signs detected. "
            "This does not guarantee that the message is safe."
        )

    # Risk score indicator

    st.markdown("### 🛡️ Risk assessment")

    st.markdown(
        f"**Overall risk indicator:** {score_value:.0f} / 100"
    )

    st.progress(int(score_value))

    st.caption(
        "0 = No detected risk indicators · 100 = Maximum risk score"
    )

    st.caption(
        "This is a rule-based screening indicator, "
        "not a calibrated probability of fraud."
    )

    # Warning signs

    st.markdown("### 🚩 Detected warning signs")

    if flags:

        st.caption(f"{len(flags)} indicator(s) detected")

        for index, flag in enumerate(flags, start=1):

            st.markdown(
                f"""
                <div class="analysis-item">
                    <strong>
                        ⚠️ &nbsp; {index}. {flag["category"]}
                    </strong>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.info(
            "No warning signs from the current detection rules were found."
        )

    # Recommended actions

    st.markdown("### 🛡️ Recommended safety actions")

    for item in advice:

        st.markdown(
            f"""
            <div class="advice-item">
                ✓ &nbsp; {item}
            </div>
            """,
            unsafe_allow_html=True
        )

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

st.markdown(
    """
    <div class="footer">
        🛡️ SCAMSHIELD AI
        <br><br>
        <em>Think Before You Trust</em>
        <br><br>
        Built for PakAngels Gen Agentic AI Hackathon
    </div>
    """,
    unsafe_allow_html=True
)
