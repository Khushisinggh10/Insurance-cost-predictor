import streamlit as st
import numpy as np
import pickle
import time

# Page config
st.set_page_config(page_title="Insurance Predictor", layout="centered")

# Custom background (insurance theme)
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1605902711622-cfb43c44367f");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Title
st.markdown("<h1 style='text-align: center; color: white;'>💰 Insurance Cost Predictor</h1>", unsafe_allow_html=True)

st.markdown("---")

st.markdown("<h3 style='color:white;'>🧾 Enter Your Details</h3>", unsafe_allow_html=True)

# Layout
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("👤 Age", min_value=18, max_value=100)
    sex = st.selectbox("⚧ Sex", ["male", "female"])
    bmi = st.number_input("⚖ BMI")

with col2:
    children = st.number_input("👶 Children", min_value=0)
    smoker = st.selectbox("🚬 Smoker", ["yes", "no"])
    region = st.selectbox("🌍 Region", ["northeast", "northwest", "southeast", "southwest"])

st.markdown("---")

# Convert inputs
sex = 1 if sex == "male" else 0
smoker = 1 if smoker == "yes" else 0

region_dict = {
    "northeast": 0,
    "northwest": 1,
    "southeast": 2,
    "southwest": 3
}

region = region_dict[region]

# Prediction button
if st.button("🔍 Predict Insurance Cost"):

    with st.spinner("Calculating your insurance cost... ⏳"):
        time.sleep(2)  # fake delay for effect
        input_data = np.array([[age, sex, bmi, children, smoker, region]])
        prediction = model.predict(input_data)

    st.balloons() 

    # Result box
    st.markdown(
        f"""
        <div style="
            background-color:#ffffff;
            padding:20px;
            border-radius:15px;
            text-align:center;
        ">
        <h2 style="color:#4CAF50;">💸 Estimated Cost</h2>
        <h1 style="color:#000;">₹ {prediction[0]:,.2f}</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Friendly message
    if smoker == 1:
        st.warning("🚬 Smoking increases insurance costs. Consider quitting for better health & savings!")
    else:
        st.success("🎉 Great! Non-smokers usually get lower insurance costs!")

st.markdown("---")

# Footer
st.markdown("<p style='text-align:center; color:white;'>Made ❤️ by Khushi</p>", unsafe_allow_html=True)