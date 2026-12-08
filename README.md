# CYVORA — AI-Powered Cybersecurity & Digital Threat Intelligence

**Tagline:** See the Threat. Stop the Risk.

CYVORA is a Streamlit-based cybersecurity awareness and triage platform for inspecting suspicious URLs, email content, SMS/WhatsApp messages and password quality. It combines explainable local heuristics with a premium glassmorphism dashboard.

> **Important:** CYVORA is an educational prototype, not a production security product. It does not use a live threat-intelligence feed, browse submitted URLs, or certify that content is safe. Findings are heuristic indicators and may produce false positives or false negatives.

## Features

- Security overview with session metrics and interactive Plotly charts
- URL structure inspection without opening submitted links
- Email phishing indicator analysis
- SMS/WhatsApp scam-pattern analysis with Pakistan-relevant examples
- Local password quality assessment; password values are never saved in scan history
- Simulated threat-intelligence briefing, clearly labelled
- Session scan history, PDF report and CSV export
- Responsive dark glassmorphism interface

## Project structure

```text
cyvora/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── modules/
│   ├── url_scanner.py
│   ├── email_analyzer.py
│   ├── scam_detector.py
│   ├── password_checker.py
│   ├── threat_intelligence.py
│   └── reports.py
├── components/
│   ├── sidebar.py
│   ├── dashboard.py
│   └── cards.py
├── assets/
│   └── styles.css
└── data/
    └── sample_data.py
```

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies and launch:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## GitHub website upload

1. Sign in to GitHub and select **New repository**.
2. Name it `cyvora`; choose Public or Private and create the repository.
3. In the repository, choose **Add file → Upload files**.
4. Upload the contents of this project folder (including `modules`, `components`, `assets`, and `data`).
5. Commit the files to the `main` branch.
6. Confirm that `app.py` and `requirements.txt` are visible at the repository root.

Do not upload `.env`, passwords, API keys, or `.streamlit/secrets.toml`.

## Deploy on Streamlit Community Cloud

1. Visit https://share.streamlit.io/ and sign in with GitHub.
2. Select **Create app** and choose the `cyvora` repository.
3. Select branch `main`.
4. Set the main file path to `app.py`.
5. Deploy and wait for the build to finish.
6. Open the app and test each navigation section, scans, reports and downloads.

The app has no API keys or external service dependencies. A successful deployment should still be confirmed by opening the live URL and running the tests above.

## Screenshots

Add screenshots after running the app:

- `screenshots/overview.png`
- `screenshots/url-scanner.png`
- `screenshots/reports.png`

## Privacy and security notes

- URL analysis is structural only; submitted URLs are never fetched.
- Password assessment is local to the Streamlit process and the raw password is not written to session history.
- Scan history is held in Streamlit session state and is not persisted to a database.
- Do not paste real credentials, private emails or sensitive personal information into a public demo.

## Current limitations / future work

- Heuristic rules are transparent but limited; they are not machine-learning classifiers.
- No live reputation, WHOIS, DNS, malware sandbox or threat-feed integration is included.
- Session history resets when the session ends.
- Production deployment would need authentication, rate limiting, privacy review, logging controls, tests and a threat-intelligence provider.
