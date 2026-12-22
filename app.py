
import streamlit as st
import pandas as pd
from datetime import datetime
from src.pipeline import analyze_message


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="CyberSieve | AI Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. SESSION STATE
# ==========================================================

if "scan_history" not in st.session_state:
    st.session_state.scan_history = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None


# ==========================================================
# 3. CUSTOM PURPLE THEME
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 5% 5%, #e9ddff, transparent 30%),
        radial-gradient(circle at 95% 95%, #f1e4ff, transparent 30%),
        #f8f6ff;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #241044,
        #452078,
        #6843a6
    );
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* HERO SECTION */

.hero {
    background: linear-gradient(
        120deg,
        #4c1d95,
        #7c3aed,
        #a855f7
    );
    padding: 35px;
    border-radius: 24px;
    color: white;
    box-shadow: 0 12px 35px rgba(109,40,217,0.2);
    animation: fadeIn 0.8s ease;
}

.hero h1 {
    color: white !important;
    font-size: 35px;
    font-weight: 800;
}

.hero p {
    color: #f3e8ff;
    font-size: 15px;
}

.shield {
    font-size: 60px;
    animation: float 3s ease-in-out infinite;
}

/* CARDS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.92);
    border: 1px solid #e8dcff;
    border-radius: 19px;
    box-shadow: 0 5px 20px rgba(109,40,217,0.07);
    transition: 0.3s ease;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        100deg,
        #7c3aed,
        #a855f7
    );
    color: white;
    border: none;
    border-radius: 13px;
    font-weight: 700;
    min-height: 45px;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(
        100deg,
        #6d28d9,
        #9333ea
    );
    color: white;
    transform: translateY(-3px);
    box-shadow: 0 7px 20px rgba(124,58,237,0.3);
}

/* INPUT BOX */

.stTextArea textarea {
    background: #fdfaff !important;
    border: 2px solid #dfd0fa !important;
    border-radius: 15px !important;
    color: #30234a !important;
    font-size: 15px !important;
}

.stTextArea textarea:focus {
    border-color: #8b5cf6 !important;
    box-shadow: 0 0 0 3px #ede9fe !important;
}

/* METRICS */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e9ddff;
    padding: 18px;
    border-radius: 17px;
}

[data-testid="stMetricValue"] {
    color: #6d28d9;
    font-weight: 800;
}

[data-testid="stMetricLabel"] {
    color: #7653a5;
}

/* ANIMATIONS */

@keyframes float {
    0%, 100% {
        transform: translateY(0);
    }

    50% {
        transform: translateY(-12px);
    }
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes glow {
    0%, 100% {
        box-shadow: 0 0 5px #c4b5fd;
    }

    50% {
        box-shadow: 0 0 20px #a78bfa;
    }
}

div.st-key-scan_button button {
    animation: glow 2s infinite;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #927eaa;
    padding: 25px;
    font-size: 13px;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 4. HELPER FUNCTIONS
# ==========================================================

def classify_verdict(verdict):

    verdict = str(verdict).upper()

    if "HIGH" in verdict:
        return "HIGH RISK"

    elif "MEDIUM" in verdict:
        return "MEDIUM RISK"

    return "LOWER RISK"


def show_hero(title, description):

    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{description}</p>
        <div class="shield">🛡️</div>
    </div>
    """, unsafe_allow_html=True)


def show_footer():

    st.markdown("---")

    st.markdown("""
    <div class="footer">
        <h3>💜 CyberSieve</h3>
        AI-Powered Spam & Phishing Threat Detection<br>
        Python • NLP • Machine Learning • Streamlit<br><br>
        Jayshree • Shruti • Anchal<br>
        Stay Safe. Stay Smart. Stay Protected.
    </div>
    """, unsafe_allow_html=True)


# ==========================================================
# 5. SIDEBAR NAVIGATION
# ==========================================================

with st.sidebar:

    st.markdown("# 🛡️ CyberSieve")

    st.caption("YOUR AI SECURITY COMPANION")

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "🔍 Message Scanner",
            "📜 Scan History",
            "ℹ️ About Project"
        ],
        index=0
    )

    st.markdown("---")

    st.markdown("### 🧠 Detection Engine")

    st.markdown("""
    **Stage 1**

    💌 NLP Spam Detection

    **Stage 2**

    🔗 URL Phishing Detection

    **Stage 3**

    🛡️ Adversarial ML Testing

    **Risk Fusion**

    📊 Combined Risk Analysis
    """)

    st.markdown("---")

    st.caption("Developed by the CyberSieve team")


# ==========================================================
# 6. DASHBOARD PAGE
# ==========================================================

if page == "🏠 Dashboard":

    show_hero(
        "💜 Welcome to CyberSieve!",
        "Your intelligent security center for spam and phishing detection."
    )

    st.write("")

    history = st.session_state.scan_history

    total = len(history)

    high = sum(
        x["risk_level"] == "HIGH RISK"
        for x in history
    )

    medium = sum(
        x["risk_level"] == "MEDIUM RISK"
        for x in history
    )

    low = sum(
        x["risk_level"] == "LOWER RISK"
        for x in history
    )

    st.markdown("## ✨ Security Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("📊 Total Scans", total)
    c2.metric("🚨 High Risk", high)
    c3.metric("⚠️ Medium Risk", medium)
    c4.metric("💚 Lower Risk", low)

    st.markdown("## 📈 Security Analytics")

    if history:

        df = pd.DataFrame(history)

        left, right = st.columns(2)

        with left:

            st.markdown("### 🎯 Risk Distribution")

            risk_data = pd.DataFrame({
                "Number of Scans": [
                    low,
                    medium,
                    high
                ]
            }, index=[
                "Lower Risk",
                "Medium Risk",
                "High Risk"
            ])

            st.bar_chart(risk_data)

        with right:

            st.markdown("### 📊 Probability Trends")

            probability_data = pd.DataFrame({
                "Spam Probability (%)":
                    df["spam_probability"].tolist(),

                "Phishing Probability (%)":
                    df["phishing_probability"].tolist()
            })

            st.line_chart(probability_data)

        st.markdown("### 🕒 Recent Scans")

        st.dataframe(
            df[
                [
                    "time",
                    "risk_level",
                    "spam_probability",
                    "phishing_probability"
                ]
            ].tail(5).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "💜 No scans yet! Visit Message Scanner "
            "to analyze your first message."
        )

    show_footer()


# ==========================================================
# 7. MESSAGE SCANNER PAGE
# ==========================================================

elif page == "🔍 Message Scanner":

    show_hero(
        "🔍 Smart Message Scanner",
        "Analyze suspicious messages and identify potentially malicious URLs."
    )

    st.write("")

    st.markdown("## 💌 Enter Your Message")

    with st.container(border=True):

        msg = st.text_area(
            "Message Content",
            height=170,
            placeholder=(
                "Example: Congratulations! You won a free iPhone. "
                "Click here to claim your prize..."
            ),
            key="message_input"
        )

        st.caption(
            "✨ Paste an SMS, email or message containing a URL."
        )

        scan_clicked = st.button(
            "🛡️ Scan My Message",
            key="scan_button",
            use_container_width=True
        )

    if scan_clicked:

        if not msg.strip():

            st.warning(
                "🌸 Please enter a message before scanning."
            )

        else:

            try:

                with st.spinner(
                    "💜 Analyzing text patterns and scanning URLs..."
                ):

                    r = analyze_message(msg)

                    spam_prob = float(r["spam_prob"])

                    max_url_prob = max(
                        (
                            float(u["phishing_prob"])
                            for u in r["urls"]
                        ),
                        default=0.0
                    )

                    verdict = str(r["verdict"])

                    risk_level = classify_verdict(verdict)

                    record = {
                        "time": datetime.now().strftime(
                            "%d-%m-%Y %I:%M:%S %p"
                        ),

                        "message": msg,

                        "spam_probability": round(
                            spam_prob * 100, 2
                        ),

                        "phishing_probability": round(
                            max_url_prob * 100, 2
                        ),

                        "risk_level": risk_level,

                        "verdict": verdict,

                        "urls": r["urls"]
                    }

                    st.session_state.latest_result = record

                    st.session_state.scan_history.append(record)

            except Exception as e:

                st.error(f"Analysis failed: {e}")

    # DISPLAY LATEST RESULT

    result = st.session_state.latest_result

    if result:

        st.markdown("---")

        st.markdown("## 📊 Threat Analysis Breakdown")

        c1, c2 = st.columns(2)

        with c1:

            st.metric(
                "💌 Spam Probability",
                f"{result['spam_probability']:.2f}%"
            )

            st.progress(
                min(
                    1.0,
                    max(0.0, result["spam_probability"] / 100)
                )
            )

        with c2:

            st.metric(
                "🔗 Maximum Phishing Risk",
                f"{result['phishing_probability']:.2f}%"
            )

            st.progress(
                min(
                    1.0,
                    max(0.0, result["phishing_probability"] / 100)
                )
            )

        # URL ANALYSIS

        st.markdown("### 🔗 Extracted URLs & Safety Scores")

        if result["urls"]:

            for u in result["urls"]:

                probability = float(u["phishing_prob"])

                with st.container(border=True):

                    st.code(u["url"])

                    st.write(
                        f"Phishing Probability: **{probability:.1%}**"
                    )

                    if probability >= 0.5:

                        st.error(
                            "🚨 Higher phishing probability"
                        )

                    else:

                        st.success(
                            "💚 Lower phishing probability"
                        )

        else:

            st.info(
                "No web URLs or domains detected."
            )

        # FINAL VERDICT

        st.markdown("### 🎀 Security Verdict")

        verdict = result["verdict"].upper()

        if "HIGH" in verdict:

            st.error(
                f"🚨 {result['verdict']}\n\n"
                "Avoid clicking suspicious links or "
                "sharing personal information."
            )

        elif "MEDIUM" in verdict:

            st.warning(
                f"⚠️ {result['verdict']}\n\n"
                "Verify the sender and website before "
                "taking action."
            )

        else:

            st.success(
                f"💚 {result['verdict']}\n\n"
                "The model assigned a lower estimated risk. "
                "This does not guarantee that the message is safe."
            )

        st.caption(
            f"Scan time: {result['time']}"
        )

        st.caption(
            "Machine learning predictions are estimates, "
            "not security guarantees."
        )

    show_footer()


# ==========================================================
# 8. SCAN HISTORY PAGE
# ==========================================================

elif page == "📜 Scan History":

    show_hero(
        "📜 Scan History",
        "Review your previous security analysis reports."
    )

    history = st.session_state.scan_history

    if history:

        df = pd.DataFrame(history)

        st.metric(
            "Total Scans",
            len(history)
        )

        st.markdown("### 🕒 Previous Reports")

        st.dataframe(
            df[
                [
                    "time",
                    "risk_level",
                    "spam_probability",
                    "phishing_probability"
                ]
            ].iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### 🔍 Individual Scan Details")

        for item in reversed(history):

            with st.expander(
                f"{item['time']} | {item['risk_level']}"
            ):

                st.write("**Original Message:**")

                st.write(item["message"])

                st.write(
                    f"Spam Probability: "
                    f"{item['spam_probability']}%"
                )

                st.write(
                    f"Phishing Probability: "
                    f"{item['phishing_probability']}%"
                )

                st.write(item["verdict"])

                if item["urls"]:

                    st.write("Extracted URLs:")

                    for u in item["urls"]:
                        st.code(u["url"])

        # CSV EXPORT

        export_df = df[
            [
                "time",
                "message",
                "risk_level",
                "spam_probability",
                "phishing_probability",
                "verdict"
            ]
        ]

        csv = export_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "📥 Download Scan History CSV",
            data=csv,
            file_name="cybersieve_scan_history.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.markdown("---")

        if st.button("🗑️ Clear Scan History"):

            st.session_state.scan_history = []

            st.session_state.latest_result = None

            st.rerun()

    else:

        st.info(
            "💜 Your history is empty. "
            "Start scanning messages!"
        )

    show_footer()


# ==========================================================
# 9. ABOUT PROJECT PAGE
# ==========================================================

elif page == "ℹ️ About Project":

    show_hero(
        "💜 About CyberSieve",
        "An intelligent two-stage spam and phishing detection framework."
    )

    st.markdown("## 🛡️ Project Architecture")

    with st.container(border=True):

        st.markdown(
            "### Stage 1 – NLP & Spam Modeling"
        )

        st.write(
            "Text preprocessing, TF-IDF vectorization "
            "and machine learning models identify spam messages."
        )

    with st.container(border=True):

        st.markdown(
            "### Stage 2 – URL Phishing Modeling"
        )

        st.write(
            "URL feature extraction and machine learning "
            "identify potentially malicious phishing links."
        )

    with st.container(border=True):

        st.markdown(
            "### Stage 3 – Adversarial ML"
        )

        st.write(
            "Tests robustness against leetspeak, homoglyphs, "
            "zero-width characters and other manipulated inputs."
        )

    with st.container(border=True):

        st.markdown(
            "### Risk Fusion"
        )

        st.write(
            "Combines message and URL analysis into a final "
            "security assessment."
        )

    st.markdown("## 👩‍💻 Project Team")

    a, b, c = st.columns(3)

    with a:

        st.markdown("### 🌸 Jayshree")

        st.write(
            "Stage 1: NLP & Spam Modeling"
        )

    with b:

        st.markdown("### 💜 Shruti")

        st.write(
            "Stage 2: URL Phishing Modeling"
        )

    with c:

        st.markdown("### 🛡️ Anchal")

        st.write(
            "Stage 3: Adversarial ML, Risk Fusion & Deployment"
        )

    st.markdown("## ⚙️ Technology Stack")

    st.write(
        "Python | NLP | TF-IDF | Scikit-learn | "
        "Streamlit | FastAPI | Pandas | Joblib"
    )

    show_footer()
