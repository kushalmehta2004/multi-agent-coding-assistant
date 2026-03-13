import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def build_orchestrator():
    from orchestrator.orchestrator import Orchestrator

    return Orchestrator()

st.set_page_config(page_title="Multi-Agent Coding Assistant", layout="wide")
st.title("Multi-Agent Coding Assistant")

task = st.text_area("Enter a feature request or bug description", height=120)

if st.button("Run Pipeline", type="primary"):
    if not task.strip():
        st.warning("Please enter a task description.")
    else:
        with st.spinner("Running agent pipeline..."):
            output = build_orchestrator().run(task)

        st.subheader("Architect")
        st.write(output.design.design_summary)
        st.code("\n".join(output.design.function_signatures), language="python")

        st.subheader("Developer")
        st.code(output.code.code, language="python")

        st.subheader("Reviewer")
        st.write({"approved": output.review.approved, "issues": output.review.issues})

        st.subheader("Tester")
        st.code(output.tests.test_code, language="python")

        st.subheader("Execution")
        st.write(output.results.model_dump())
