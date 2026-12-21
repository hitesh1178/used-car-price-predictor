import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Car Price Predictor", page_icon="🚗", layout="centered")

@st.cache_resource
def load_artifacts():
    artifacts = []
    for filename in ("model.pkl", "scaler.pkl", "columns.pkl"):
        with open(filename, "rb") as file:
            artifacts.append(pickle.load(file))
    return tuple(artifacts)

@st.cache_data
def load_dataset():
    data = pd.read_csv("Car Dataset Processed.csv")
    data = data.drop(columns=["Unnamed: 0"], errors="ignore")
    data["brand"] = data["car_name"].astype(str).str.split().str[0]
    return data

try:
    model, scaler, columns = load_artifacts()
    df = load_dataset()
except Exception:
    st.error("Unable to load the model or dataset. Check the project files.")
    st.stop()

# Custom CSS
st.markdown("""
<style>
:root {
  --bg0: #050816;
  --bg1: #0b1220;
  --border: #22324c;
  --text: #eef2ff;
  --accent: #60a5fa;
  --accent2: #a78bfa;
}

/* Base */
html, body, [class*="css"] {
  font-family: Inter, system-ui, sans-serif;
  background: linear-gradient(180deg, var(--bg1), var(--bg0));
  color: var(--text);
}

#MainMenu, footer, header {
  visibility: hidden;
}

.block-container {
  max-width: 920px;
  padding-top: 1.5rem;
}

/* 🔥 NEW HEADER */
.hero {
  text-align: center;
  margin-bottom: 1.5rem;
}

.hero-title {
  font-size: 2.6rem;
  font-weight: 900;
  letter-spacing: 0.5px;
  background: linear-gradient(90deg, #ffffff, #60a5fa, #a78bfa);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  text-shadow: 0 0 30px rgba(96,165,250,0.25);
  animation: fadeIn 0.6s ease-in;
}

/* Card */
.card {
  background: rgba(15, 23, 42, 0.68);
  border-radius: 18px;
  padding: 1.2rem;
  backdrop-filter: blur(12px);
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
  background: rgba(255,255,255,0.04) !important;
  border: 1px solid var(--border) !important;
  border-radius: 10px !important;
  color: #ffffff !important;
}

/* Button */
.stButton > button {
  background: linear-gradient(90deg, var(--accent), var(--accent2));
  color: #fff;
  border-radius: 12px;
  height: 45px;
  font-weight: 700;
  transition: 0.2s;
}
.stButton > button:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(96,165,250,0.3);
}

/* Result */
.result {
  margin-top: 1rem;
  padding: 1rem;
  border-radius: 14px;
  background: rgba(255,255,255,0.05);
  text-align: center;
  font-size: 1.15rem;
  font-weight: 700;
  animation: fadeIn 0.4s ease;
}

/* Animation */
@keyframes fadeIn {
  from {opacity:0; transform: translateY(10px);}
  to {opacity:1; transform: translateY(0);}
}
</style>
""", unsafe_allow_html=True)

# ✅ FIXED HEADER
st.markdown("""
<div class="hero">
  <div class="hero-title">AI Car Price Predictor</div>
  <p>VEHICLE VALUATION / MACHINE LEARNING</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)

# Form
brand = st.selectbox("Select Brand", sorted(df["brand"].unique()))

models = sorted(df[df["brand"] == brand]["car_name"].unique().tolist())
models.append("Other (Enter Manually)")
selected_model = st.selectbox("Select Model", models)

car_name = st.text_input("Enter Car Name") if selected_model == "Other (Enter Manually)" else selected_model

col1, col2 = st.columns(2)

with col1:
    ownership = st.selectbox("Ownership", ["First Owner", "Second Owner", "Third Owner"])
    year = st.number_input("Manufacturing Year", 2000, 2024, 2018)
    kms = st.number_input("Kilometers Driven", 0, 300000, 50000)
    seats = st.number_input("Seats", 2, 10, 5)

with col2:
    engine = st.number_input("Engine CC", 700, 5000, 1200)
    power = st.number_input("Max Power (bhp)", 30, 400, 80)
    mileage = st.number_input("Mileage (kmpl)", 5.0, 40.0, 18.0)
    torque = st.number_input("Torque (Nm)", 50, 500, 150)

fuel = st.radio("Fuel Type", ["Petrol", "Diesel"], horizontal=True)

st.caption("Estimates depend on training data and are not guaranteed market valuations.")
if st.button("Predict Price", use_container_width=True):
    if "car_name_" + car_name not in columns:
        st.error("This car model is not supported by the trained model. Select a known model.")
        st.stop()
    input_data = pd.DataFrame([[0]*len(columns)], columns=columns)

    input_data["seats"] = seats
    input_data["kms_driven"] = kms
    input_data["manufacturing_year"] = year
    input_data["mileage(kmpl)"] = mileage
    input_data["engine(cc)"] = engine
    input_data["max_power(bhp)"] = power
    input_data["torque(Nm)"] = torque

    for col in [
        "car_name_" + car_name,
        "fuel_type_" + fuel,
        "ownership_" + ownership,
        "transmission_Manual"
    ]:
        if col in input_data.columns:
            input_data[col] = 1

    scaled = scaler.transform(input_data)
    prediction = model.predict(scaled)[0]

    st.markdown(
        f'<div class="result">Estimated Price: ₹ {round(prediction, 2)} Lakhs</div>',
        unsafe_allow_html=True
    )

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("Developed by [Hitesh Prajapati](https://github.com/hitesh1178)")