"""Streamlit user interface."""
import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")


def get_api_key() -> str:
    """Read the key from Streamlit secrets, or ask for it in the sidebar."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        return st.sidebar.text_input("Groq API key", type="password")


api_key = get_api_key()
topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Generate report", type="primary"):
    if not api_key:
        st.error("Add your Groq API key in the app's Secrets or in the sidebar.")
    elif not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        try:
            with st.spinner("Researching... this can take a minute or two."):
                st.session_state.report = run_research(topic.strip(), api_key)
        except Exception as error:
            st.session_state.pop("report", None)
            st.error(f"Something went wrong: {error}")

# session_state keeps the report on screen after clicking Download
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        data=st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
    )
