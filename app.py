import os

# Turn off CrewAI telemetry. This must run before CrewAI is imported.
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings, under Secrets.")
    st.stop()

topic = st.text_input("Research topic", placeholder="AI in healthcare in 2026")

if st.button("Write report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Researching. This can take a minute or two..."):
            try:
                st.session_state.report = run_research(topic.strip(), api_key)
                st.session_state.topic = topic.strip()
            except Exception as error:
                st.session_state.pop("report", None)
                st.error(f"Could not write the report: {error}")

# session_state keeps the report on screen after a download click
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        data=st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
    )
