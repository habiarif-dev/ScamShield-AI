# 🛡️ ScamShield AI

### Think Before You Trust

ScamShield AI is a Pakistan-focused AI-assisted suspicious message screening application designed to help users identify potential online scams, phishing attempts, fraudulent prize claims, suspicious job offers, and other misleading messages.

It combines a hybrid rule-based detection engine with Google's Gemini AI for additional contextual analysis.

## Features

- Hybrid rule-based message analysis
- Gemini AI contextual analysis (optional)
- Risk classification: Low, Medium, and High
- Risk scoring and suspicious pattern detection
- Warning signs and safety recommendations
- Text message analysis
- TXT, PDF, DOCX, and CSV file support
- Responsive Streamlit interface
- Privacy notice and optional AI analysis

## Technology Stack

- Python
- Streamlit
- Google Gemini API (`google-genai`)
- Regular Expressions
- Pandas
- Python-dotenv
- Hybrid rule-based detection

## How It Works

1. User enters a suspicious message or uploads a supported file.
2. The hybrid detection engine checks for suspicious patterns.
3. A risk score and risk classification are generated.
4. Warning signs and safety recommendations are displayed.
5. If enabled, Gemini AI provides additional contextual analysis.

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/habiarif-dev/ScamShield-AI.git
   ```

2. Open the project folder:

   ```bash
   cd ScamShield-AI
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_gemini_api_key
   ```

5. Start the application:

   ```bash
   streamlit run app.py
   ```

## Privacy and Security

- Gemini contextual analysis is optional.
- When enabled, submitted message content is sent to Google's Gemini API.
- Avoid submitting passwords, OTPs, PINs, or other sensitive personal information.
- Never upload your `.env` file or expose your API key publicly.

## Important Disclaimer

ScamShield AI provides automated risk screening, not proof of fraud. Its results may include false positives or false negatives. Users should independently verify suspicious messages through official channels.

## Hackathon Project

Developed for the **PakAngels Gen Agentic AI Hackathon**.

**Think Before You Trust.**