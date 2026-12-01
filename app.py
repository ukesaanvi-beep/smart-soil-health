
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="Smart Soil Health Advisor",
    page_icon="🌱",
    layout="centered"
)

# Green agriculture theme
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #102719, #183d29);
}
h1, h2, h3, p, label {
    color: #f1f8e9 !important;
}
.stButton > button {
    background-color: #4caf50;
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: bold;
    width: 100%;
}
[data-testid="stMetric"] {
    background: #245638;
    padding: 18px;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# App heading
st.title("🌱 Smart Soil Health Advisor")
st.write("### AI-Based Soil Health Prediction System")
st.caption("Class 12 CBSE Artificial Intelligence Project")

st.divider()

# Load dataset
try:
    data = pd.read_csv("soil.csv")

    required = ["pH", "N", "P", "K", "Clay", "SOC", "AWC"]

    if not all(col in data.columns for col in required):
        st.error("Please check the column names in soil.csv.")
        st.stop()

    if data.empty:
        st.error("The soil dataset is empty.")
        st.stop()

except Exception as e:
    st.error(f"Could not load soil.csv: {e}")
    st.stop()

# Train AI models
X = data[["pH", "N", "P", "K", "Clay"]]

soc_model = LinearRegression()
soc_model.fit(X, data["SOC"])

awc_model = LinearRegression()
awc_model.fit(X, data["AWC"])

# Soil input form
st.header("🌾 Enter Soil Details")

with st.form("soil_form"):

    col1, col2 = st.columns(2)

    with col1:
        ph = st.number_input(
            "Soil pH", 0.0, 14.0, 6.5
        )
        n = st.number_input(
            "Nitrogen (N)", min_value=0.0, value=150.0
        )
        p = st.number_input(
            "Phosphorus (P)", min_value=0.0, value=18.0
        )

    with col2:
        k = st.number_input(
            "Potassium (K)", min_value=0.0, value=130.0
        )
        clay = st.number_input(
            "Clay %", 0.0, 100.0, 20.0
        )
        acres = st.number_input(
            "Land Size (Acres)", min_value=0.1, value=2.0
        )

    submitted = st.form_submit_button(
        "🌱 Predict Soil Health"
    )

if submitted:

    farm = pd.DataFrame(
        [[ph, n, p, k, clay]],
        columns=["pH", "N", "P", "K", "Clay"]
    )

    soc = round(float(soc_model.predict(farm)[0]), 2)
    awc = round(float(awc_model.predict(farm)[0]), 1)

    st.divider()
    st.header("📊 AI Prediction Results")

    col1, col2 = st.columns(2)

    col1.metric("Predicted SOC", f"{soc}%")
    col2.metric("Predicted AWC", f"{awc} mm/m")

    # SOC chart
    st.subheader("SOC Prediction Chart")

    chart_data = pd.DataFrame({
        "SOC (%)": [soc, 0.75]
    }, index=["Predicted SOC", "Reference threshold"])

    st.bar_chart(chart_data)

    # Soil status
    if soc < 0.75:

        missing = round(0.75 - soc, 2)

        st.error("⚠️ Soil Status: LOW SOC")

        st.write(
            f"Additional organic carbon needed to reach "
            f"the reference threshold: {missing}%"
        )

        st.subheader("🌿 Organic Improvement Suggestions")

        st.write("1. Add 5 tonnes of cow-dung compost (FYM) per acre.")
        st.write("2. Grow Dhaincha green manure before sowing.")
        st.write("3. Cover soil with dry leaves (mulching).")

        profit = round((missing / 0.1) * 4500 * acres)

        st.success(
            f"Estimated Financial Benefit: ₹{profit:,} per year"
        )

        hindi_report = (
    f"Namaste kisan bhai. Aapki mitti mein organic carbon "
    f"ki matra thodi kam hai. Aapki mitti ka SOC "
    f"{soc} percent hai aur paani rokne ki kshamta "
    f"{awc} hai. Mitti ko behtar banane ke liye "
    f"har acre mein 5 tonne gobar ki khaad daalein. "
    f"Buwai se pehle Dhaincha ugaayein aur mitti par "
    f"sukhe patton ki parat bichhayein. "
    f"Is project ke hisaab se anumaanit aarthik laabh "
    f"{profit} rupaye prati saal ho sakta hai. Dhanyavaad."
        
     )

    else:

        st.success("✅ Soil Status: HEALTHY SOC")

        st.write(
            "Your predicted SOC has reached the reference "
            "threshold. Continue suitable soil management."
        )
        hindi_report = (
    f"Namaste kisan bhai. Aapki mitti ka SOC "
    f"{soc} percent hai aur paani rokne ki kshamta "
    f"{awc} hai. Aapki mitti mein organic carbon ka "
    f"star achha hai. Mitti ki sehat banaye rakhne ke "
    f"liye saal mein ek baar compost ya gobar ki khaad "
    f"daalte rahein. Dhanyavaad."
        )

        

    # Hindi voice report
    st.divider()
    st.subheader("🔊 Hindi Voice Report")

    try:
        audio_file = BytesIO()
        speech = gTTS(text=hindi_report, lang="hi")
        speech.write_to_fp(audio_file)
        audio_file.seek(0)

        st.audio(audio_file, format="audio/mp3")

    except Exception:
        st.warning(
            "Hindi voice report is temporarily unavailable. "
            "Please check the internet connection and try again."
        )

    st.caption(
        "Predictions are based on the project's sample dataset. "
        "Financial benefit is an estimate using the project's formula."
    )

st.divider()

st.caption(
    "🌱 Smart Soil Health Advisor | Class 12 CBSE AI Project"
  )
  

  
