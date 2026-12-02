import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI Interview Assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Ashik")

role = st.selectbox("job role",["python developer","data analyst","full stack developer"])
