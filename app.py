import io

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from agents.orchestrator import scan_message
from scamshield_theme import apply_theme, capability_pills, footer, hero, item, risk_card


# ==================================================
# PAGE CONFIGURATION AND THEME
# ==================================================

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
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
    st.markdown("🔴 **High**: serious warning signs")
    st.markdown("🟡 **Medium**: verify before acting")
    st.markdown("🟢 **Low**: no major indicators found")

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
