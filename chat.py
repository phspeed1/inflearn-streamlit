# pip install langchain langchain-core langchain-openai python-dotenv langchain-pinecone langchainhub pinecone-client streamlit python-dotenv

import streamlit as st
from dotenv import load_dotenv
from llm import get_ai_response



st.set_page_config(page_title="소득세 챗봇", page_icon="🤖")
st.title("🍰 소득세 챗봇")
st.caption("소득세 관련 질문에 답변해 드립니다.")

load_dotenv(override=True)


if "message_list" not in st.session_state:
    st.session_state.message_list = []

print(f"before == {st.session_state.message_list}")
for message in st.session_state.message_list:
    with st.chat_message(message["role"]):
        st.write(message["content"])



if user_question := st.chat_input(placeholder="소득세에 대해 궁금한 점이 있나요?"):
    with st.chat_message("user"):
        st.write(user_question)
    st.session_state.message_list.append({"role": "user", "content": user_question})            

    with st.spinner("AI가 소득세에 대해 답변을 찾는 중입니다..."):
        ai_response = get_ai_response(user_question)
        with st.chat_message("ai"):
            ai_message = st.write_stream(ai_response)
            st.session_state.message_list.append({"role": "ai", "content": ai_message})            
print(f"after === {st.session_state.message_list}")

