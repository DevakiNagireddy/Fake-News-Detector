import streamlit as st
import google.generativeai as genai
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# ==============================
# 🔐 Load API Key from .env
# ==============================
load_dotenv()  
api_key = os.getenv("API_KEY")

if not api_key:
    st.error("❌ API key not found. Please create a .env file with your API key.")
else:
    genai.configure(api_key=api_key)

 # Replace with your actual key

# ==============================
# 🌐 Streamlit Page Setup
# ==============================
st.set_page_config(page_title="Fake News Detector", page_icon="📰", layout="centered")

st.markdown(
    """
    <h1 style='text-align:center; color:#2596be;'>📰 Fake News Detector</h1>
 <br>
    """,
    unsafe_allow_html=True
)

# ==============================
# 📝 User Input
# ==============================
news_text = st.text_area("Enter the news article you'd like to verify:", height=200)

# ==============================
# 🚀 Prediction Section
# ==============================
if st.button("🔍 Check News"):
    if news_text.strip() == "":
        st.warning("⚠️ Please enter some news content to analyze.")
    else:
        with st.spinner("Analyzing news... Please wait ⏳"):
            try:
                model = genai.GenerativeModel("gemini-2.0-flash")

                prompt = f"""
                You are a fact-checking assistant.
                Analyze the following news article and determine if it seems Fake or Real.
                Respond in the format:
                - Label: [Fake / Real / Unsure]
                - Explanation: One short reason why.

                News: {news_text}
                """

                response = model.generate_content(prompt)
                result = response.text.strip()

                # ==============================
                # 🎨 Display Result with Colors
                # ==============================
                if "Fake" in result:
                    color = "red"
                elif "Real" in result:
                    color = "green"
                else:
                    color = "orange"

                st.markdown(
                    f"<div style='background-color:{color}; color:white; padding:15px; border-radius:10px; text-align:center; font-size:18px;'>"
                    f"<b>{result}</b></div>",
                    unsafe_allow_html=True,
                )

            except Exception as e:
                st.error(f"❌ Error: {e}")

# ==============================
# 📘 Footer
# ==============================
st.markdown(
    """
    <hr>
    <div style='text-align:center; color:grey;'>
        Developed by <b>N.DEVAKI NANDINI</b> 
    </div>
    """,
    unsafe_allow_html=True
)