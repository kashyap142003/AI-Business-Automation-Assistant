import streamlit as st
from config import OPENAI_API_KEY
from prompts import meeting_notes
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

st.title("AI Meeting Notes Generator")
st.write("What can I help you with")

notes = st.text_area("Enter your meeting notes here")

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    model="gpt-4o-mini",
    temperature = 0.2
    )

notes_template = PromptTemplate(
    input_variables= ["notes"],
    template = meeting_notes
)

notes_chain = notes_template | llm | StrOutputParser()

if st.button("Generate Notes"):
    with st.spinner("Generating Notes"):
        result = notes_chain.invoke({"notes": notes})
        st.write(result)