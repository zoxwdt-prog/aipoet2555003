import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])

st.title("인공지능 시인")
subject = st.text_input("시의 주제를 입력해주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    if subject.strip():
        with st.spinner("시 작성중 ..."):
            result = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=subject + "에 대한 시를 써줘"
            )
            st.write(result.text)
    else:
        st.warning("시의 주제를 입력해주세요.")
