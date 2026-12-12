
from flask import Flask, request
from html import escape

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        job = request.form.get("job", "").lower()
        company = escape(request.form.get("company", "").strip() or "Not provided")
        recruiter = escape(request.form.get("recruiter", "").strip() or "Not provided")

        score = 0
        warnings = []

        risky_words = {
            "registration fee": 35,
            "processing fee": 35,
            "security deposit": 35,
            "joining fee": 35,
            "pay to apply": 35,
            "guaranteed income": 20,
            "easy money": 20,
            "limited vacancies": 10,
            "urgent hiring": 10,
            "send otp": 40,
            "share otp": 40,
            "upi pin": 40,
            "bank password": 40
        }

        for phrase, points in risky_words.items():
            if phrase in job:
                score += points
                warnings.append(phrase.title())

        score = min(score, 100)

        if score >= 50:
            status = "HIGH RISK"
            risk_color = "#ff5c75"
        elif score >= 25:
            status = "MEDIUM RISK"
            risk_color = "#ffbf55"
        else:
            status = "LOW RISK"
            risk_color = "#42dfb2"

        warning_html = "".join(
            f"<li>{escape(item)}</li>" for item in warnings
        ) if warnings else "<li>No listed warning indicators found.</li>"

        result = f"""
        <section class="result-card">
            <div class="section-tag">ANALYSIS REPORT</div>
            <h2>Screening Result</h2>

            <div class="risk-status" style="color: {risk_color};">
                {status}
            </div>

            <div class="score-line">
                <span class="score-number">{score}</span>
                <span class="score-total">/ 100</span>
            </div>

            <p class="muted">Detected risk score</p>

            <div class="meter">
                <div class="meter-fill"
                     style="width: {score}%; background: {risk_color};">
                </div>
            </div>

            <div class="meter-labels">
                <span>0 — LOW</span>
                <span>50 — HIGH</span>
                <span>100</span>
            </div>

            <div class="details-grid">
                <div class="detail-box">
                    <span>COMPANY</span>
                    <strong>{company}</strong>
                </div>
                <div class="detail-box">
                    <span>RECRUITER</span>
                    <strong>{recruiter}</strong>
                </div>
            </div>

            <h3>Warning Indicators</h3>
            <ul class="warning-list">{warning_html}</ul>

            <p class="disclaimer">
                This is an initial screening tool, not proof that a job
                is genuine or fraudulent. Always verify independently.
            </p>
        </section>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>JobShield | Job Safety Scanner</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                padding: 30px 16px;
                font-family: Arial, sans-serif;
                background: #080f1c;
                color: #e8f0fa;
            }}

            .container {{
                max-width: 850px;
                margin: auto;
            }}

            .topbar {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 12px;
                margin-bottom: 35px;
                flex-wrap: wrap;
            }}

            .brand {{
                font-size: 25px;
                font-weight: bold;
                color: #46e5c0;
                letter-spacing: 1px;
            }}

            .online {{
                color: #46e5c0;
                border: 1px solid #245b57;
                background: #102b2b;
                padding: 8px 12px;
                border-radius: 20px;
                font-size: 12px;
            }}

            .hero {{
                margin-bottom: 25px;
            }}

            .tag {{
                color: #46e5c0;
                font-size: 11px;
                letter-spacing: 3px;
                font-weight: bold;
            }}

            h1 {{
                font-size: 38px;
                margin: 12px 0;
            }}

            .subtitle, .muted {{
                color: #91a4ba;
                line-height: 1.6;
            }}

            .panel, .result-card {{
                background: #101d2e;
                border: 1px solid #24364b;
                border-radius: 16px;
                padding: 25px;
                margin-top: 22px;
            }}

            .panel h2, .result-card h2 {{
                margin-top: 0;
            }}

            .section-tag {{
                color: #46e5c0;
                font-size: 11px;
                letter-spacing: 2px;
                margin-bottom: 12px;
            }}

            label {{
                display: block;
                color: #b9c8d9;
                font-size: 13px;
                margin: 18px 0 8px;
            }}

            input, textarea {{
                width: 100%;
                padding: 14px;
                background: #091421;
                color: #edf5ff;
                border: 1px solid #30445b;
                border-radius: 9px;
                font-size: 15px;
                margin-top: 8px;
                outline: none;
            }}

            input:focus, textarea:focus {{
                border-color: #46e5c0;
            }}

            textarea {{
                height: 150px;
                resize: vertical;
            }}

            button {{
                width: 100%;
                margin-top: 22px;
                padding: 15px;
                border: none;
                border-radius: 9px;
                background: #36d8b5;
                color: #07151b;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }}

            button:hover {{
                background: #65f0d0;
            }}

            .risk-status {{
                font-size: 20px;
                font-weight: bold;
                margin-top: 20px;
            }}

            .score-line {{
                margin-top: 12px;
            }}

            .score-number {{
                font-size: 58px;
                font-weight: bold;
            }}

            .score-total {{
                color: #91a4ba;
                font-size: 20px;
            }}

            .meter {{
                width: 100%;
                height: 13px;
                background: #26364a;
                border-radius: 20px;
                overflow: hidden;
                margin-top: 15px;
            }}

            .meter-fill {{
                height: 100%;
                border-radius: 20px;
                transition: width 0.4s ease;
            }}

            .meter-labels {{
                display: flex;
                justify-content: space-between;
                color: #91a4ba;
                font-size: 10px;
                margin-top: 8px;
            }}

            .details-grid {{
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 12px;
                margin-top: 25px;
            }}

            .detail-box {{
                background: #0a1726;
                border: 1px solid #26394e;
                padding: 14px;
                border-radius: 9px;
                overflow-wrap: anywhere;
            }}

            .detail-box span {{
                display: block;
                color: #46e5c0;
                font-size: 10px;
                margin-bottom: 8px;
            }}

            .detail-box strong {{
                font-size: 14px;
            }}

            .warning-list {{
                color: #ffbd72;
                line-height: 1.9;
            }}

            .disclaimer {{
                color: #91a4ba;
                font-size: 12px;
                line-height: 1.6;
                border-top: 1px solid #26394e;
                padding-top: 15px;
                margin-top: 22px;
            }}

            .footer {{
                text-align: center;
                color: #62778e;
                font-size: 11px;
                margin-top: 35px;
            }}

            @media (max-width: 550px) {{
                h1 {{
                    font-size: 29px;
                }}

                .details-grid {{
                    grid-template-columns: 1fr;
                }}

                .panel, .result-card {{
                    padding: 18px;
                }}
            }}
        </style>
    </head>

    <body>
        <div class="container">

            <div class="topbar">
                <div class="brand">🛡 JOBSHIELD</div>
                <div class="online">● SYSTEM ONLINE</div>
            </div>

            <div class="hero">
                <div class="tag">CYBERSECURITY • JOB PROTECTION</div>
                <h1>Stay Alert.<br>Stay Protected.</h1>
                <p class="subtitle">
                    Screen job offers for common recruitment scam
                    warning signs before you proceed.
                </p>
            </div>

            <div class="panel">
                <div class="section-tag">JOB OFFER SCANNER</div>
                <h2>Analyze a Job Offer</h2>
                <p class="muted">
                    Enter the available details below to screen the job
                    description for suspicious phrases.
                </p>

                <form method="POST">
                    <label>Company Name
                        <input type="text" name="company"
                               placeholder="Enter company name">
                    </label>

                    <label>Recruiter Name
                        <input type="text" name="recruiter"
                               placeholder="Enter recruiter name">
                    </label>

                    <label>Job Description
                        <textarea name="job"
                            placeholder="Paste the job offer description here..."
                            required></textarea>
                    </label>

                    <button type="submit">SCAN JOB OFFER →</button>
                </form>
            </div>

            {result}
            <div class="panel">
    <h2>🛡 Company Safety Checklist</h2>
    <p>Verify these details before accepting a job offer.</p>

    <div class="check-item">
        <strong>01. Official Website</strong>
        <p>Check the company's official website.</p>
    </div>

    <div class="check-item">
        <strong>02. Company Email</strong>
        <p>Check whether the recruiter uses an official company email.</p>
    </div>

    <div class="check-item">
        <strong>03. Registration Details</strong>
        <p>Verify company registration through official sources.</p>
    </div>

    <div class="check-item">
        <strong>04. Interview Process</strong>
        <p>Be cautious of job offers without proper interviews.</p>
    </div>

    <div class="check-item">
        <strong>05. Payment Safety</strong>
        <p>Never pay suspicious recruitment fees or share OTPs and UPI PINs.</p>
    </div>
</div>

            <div class="footer">
                JOBSHIELD • INITIAL JOB SCAM SCREENING PROTOTYPE
            </div>

        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
     