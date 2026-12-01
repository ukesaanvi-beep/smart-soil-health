
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Smart Soil Health Advisor",
                   page_icon="🌱")

st.title("🌱 Smart Soil Health Advisor")
st.write("AI-Based Soil Health Prediction System")

# Load dataset
data = pd.read_csv("soil.csv")

X = data[["pH", "N", "P", "K", "Clay"]]

soc_model = LinearRegression()
soc_model.fit(X, data["SOC"])

awc_model = LinearRegression()
awc_model.fit(X, data["AWC"])

st.header("Enter Soil Details")

ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)
n = st.number_input("Nitrogen (N)", min_value=0.0, value=150.0)
p = st.number_input("Phosphorus (P)", min_value=0.0, value=18.0)
k = st.number_input("Potassium (K)", min_value=0.0, value=130.0)
clay = st.number_input("Clay %", 0.0, 100.0, 20.0)
acres = st.number_input("Land Size (Acres)", min_value=0.1, value=2.0)

if st.button("Predict Soil Health"):

    farm = pd.DataFrame(
        [[ph, n, p, k, clay]],
        columns=["pH", "N", "P", "K", "Clay"]
    )

    soc = round(soc_model.predict(farm)[0], 2)
    awc = round(awc_model.predict(farm)[0], 1)

    st.subheader("AI Prediction Results")

    st.metric("Predicted SOC", str(soc) + "%")
    st.metric("Predicted AWC", str(awc) + " mm/m")

    if soc < 0.75:

        missing = round(0.75 - soc, 2)

        st.error("Soil Status: LOW SOC")

        st.write("More organic carbon is needed:", missing, "%")

        st.subheader("Organic Improvements")

        st.write("1. Add 5 tonnes of cow-dung compost (FYM) per acre.")
        st.write("2. Grow Dhaincha green manure before sowing.")
        st.write("3. Cover soil with dry leaves (mulching).")

        profit = round((missing / 0.1) * 4500 * acres)

        st.success(
            f"Estimated Financial Benefit: Rs. {profit:,} per year"
        )

    else:
        st.success("Soil Status: HEALTHY SOC")
        st.write("Keep adding compost once a year.")

st.caption("Class 12 CBSE Artificial Intelligence Project")
  
