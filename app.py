"""Streamlit user interface."""
import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")


def get_api_key() -> str:
    """Read the key from Streamlit secrets, or ask for it in the sidebar."""
    try:
        key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        key = st.sidebar.text_input(
            "Groq API key",
            type="password",
            placeholder="gsk_...",
            autocomplete="new-password",  # stops the browser filling in a saved password
            help="Paste your key, then press Enter.",
        )
    return str(key).strip()


api_key = get_api_key()
topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Generate report", type="primary"):
    if not api_key:
        st.error("No Groq API key received. Paste it in the sidebar and press Enter.")
    elif not api_key.startswith("gsk_"):
        st.error("That doesn't look like a Groq key. It should start with gsk_.")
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
