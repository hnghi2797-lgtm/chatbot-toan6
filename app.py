import streamlit as st
from openai import OpenAI

# Kết nối OpenAI API (dùng khóa API của bạn)
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("🤖 Chatbot Toán 6")
st.write("Trợ lý AI hỗ trợ giải bài tập môn Toán lớp 6")

# Nhập đề toán
user_input = st.text_input("Nhập đề toán của bạn:")

if user_input:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Bạn là trợ lý AI giúp học sinh lớp 6 giải toán từng bước dễ hiểu."},
            {"role": "user", "content": user_input}
        ]
    )

    st.write("### Gợi ý giải:")
    st.write(response.choices[0].message.content)
