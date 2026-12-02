import streamlit as st
from groq import Groq
st.set_page_config (page_title = "AI-Interview-Assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by Sarika Sri S")
role = st.selectbox("jon role",["python developer","java analyst","full stack developer"])
key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key = key)
prompt = "generate 5 interview questions for the role of"+ role 
if st.button("generate response"):
  response = client.chat.completions.create(
    model = "openai/gpt-oss-safeguard-20b",
    messages = [{"role":"system","content":"you are a 10 years experienced Technical interviewer"},
                {"role":"user","content":prompt}],
    temperature=0.7)
  output = response.choices[0].message.content
  st.write(output)
