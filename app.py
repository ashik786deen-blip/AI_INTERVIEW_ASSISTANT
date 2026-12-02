import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI Interview Assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Ashik")

role = st.selectbox("job role",["python developer","Data analyst","Full stack developer"])

key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key =key)
prompt = "Generate 5 interview questions for the role of "+role
if st.button("Generate Response"):
  response = client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages = [ { "role":"system","content":"you are a 10 years experienced technical interviewer"},
                { "role":"user","content": prompt}],
    temperature = 0.7)
  output = response.choices[0].message.content
  st.write(output)
