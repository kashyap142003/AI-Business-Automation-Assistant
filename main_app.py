import streamlit as st

st.set_page_config(
    page_title = "AI Business Automation Assistant",
    page_icon = "🤖"
)

st.title("AI Business Autoamtion Assistant")
st.write("Welcome! Choose a tool from the sidebar to get started.")

st.markdown("""
### Available Tools:
- 📧 **Email Generator** - Draft professional emails
- 📝 **Meeting Notes** - Summarize meeting notes
- 📄 **Proposal Generator** - Create business proposals
""")