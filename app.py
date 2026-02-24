import streamlit as st
import os
from dotenv import load_dotenv
from PIL import Image
import plotly.express as px
import pandas as pd
from groq import Groq

# -------------------------------
# Load API Key
# -------------------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="AI Health Dashboard",
    layout="wide"
)

# -------------------------------
# Header
# -------------------------------
st.title("🏥 Smart Health-Assist Dashboard")
st.markdown("Analyze symptoms and track daily health metrics.")

# -------------------------------
# Sidebar Tracker
# -------------------------------
st.sidebar.header("Daily Tracker")

water = st.sidebar.slider(
    "Water Intake (Liters)", 0.0, 5.0, 2.0
)

calories = st.sidebar.number_input(
    "Calories Consumed", 0, 4000, 1500
)

# -------------------------------
# Metrics
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "Water Goal",
    f"{water} L",
    f"{round(water-3.0,1)} vs Goal"
)

col2.metric(
    "Calories",
    f"{calories} kcal",
    f"{calories-2000} vs Target"
)

col3.metric("Health Status", "Active ✅")

# -------------------------------
# AI Analyzer
# -------------------------------
st.subheader("AI Symptom Analyzer")

user_input = st.text_area(
    "Describe symptoms"
)

uploaded_file = st.file_uploader(
    "Upload Medical Report",
    type=["jpg", "png", "jpeg"]
)

if st.button("Analyze with AI"):

    if not user_input and not uploaded_file:
        st.warning("Enter symptoms or upload report")

    else:

        prompt = """
You are a professional medical assistant.

Provide:
1. Possible explanation
2. 3-4 precautions
3. Doctor summary
4. Disclaimer: Not medical advice
"""

        with st.spinner("Analyzing..."):

            try:

                if uploaded_file:
                    img = Image.open(uploaded_file)
                    st.image(img, width=300)

                    message = prompt + \
                        "\nUser uploaded a medical report image."

                else:
                    message = prompt + \
                        "\nSymptoms:\n" + user_input

                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {
                            "role": "user",
                            "content": message
                        }
                    ]
                )

                result = response.choices[0].message.content

                st.success("Analysis Complete ✅")
                st.write(result)

            except Exception as e:
                st.error(f"Error: {e}")

# -------------------------------
# Weekly Chart
# -------------------------------
st.divider()
st.subheader("Weekly Health Trend")

data = pd.DataFrame({
    "Day": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
    "Calories":[1800,2100,1900,2300,1500,2500,2000]
})

fig = px.line(
    data,
    x="Day",
    y="Calories",
    markers=True
)

st.plotly_chart(fig, use_container_width=True)