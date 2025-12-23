import streamlit as st
from prompts import proposal_prompt
from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


st.title("AI Proposal Generator")
st.subheader("📄 Proposal Draft Generator")
st.write("What can I help you today?")

requirements = st.text_area("Enter your client requirement here.")

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    model="gpt-4o-mini",
    temperature = 0.2
    )

prompt_template = PromptTemplate(
    input_variables=["requirements"],
    template = proposal_prompt
)

chain = prompt_template | llm | StrOutputParser()

if st.button("Generate Proposal"):
    with st.spinner("Generating Propsal"):
        result = chain.invoke({
            "requirements" : requirements
        })
        st.write(result)