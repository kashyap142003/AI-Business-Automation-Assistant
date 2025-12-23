from config import OPENAI_API_KEY
import streamlit as st
from prompts import email_generator
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

st.title("AI Email Generator")
st.write("What can I help you with")

purpose = st.text_input("Enter email purpose: ")
tone = st.text_input("Enter your email tone: ")
key_points = st.text_area("Enter key points which you want to include in your email: ")

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    model="gpt-4o-mini",
    temperature = 0.3
    )

email_template = PromptTemplate(
    input_variables = ["purpose", "tone", "key_points"],
    template = email_generator
)

email_chain = email_template | llm | StrOutputParser()



if st.button("Generate Email"):
    with st.spinner("Generating Email"):
        result = email_chain.invoke({
        "purpose": purpose,
        "tone": tone,
        "key_points": key_points
        })
        st.write(result)