import streamlit as st
from graph import build_graph
from data.resources import load_dummy_resources

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="BA Agent – Project Planner",
    layout="wide"
)

st.title("🧠 BA Agent – Project Intake & Planning")
st.caption("LangGraph-based Business Analyst Agent (POC)")

# -------------------------
# Input Section
# -------------------------
st.header("📥 New Project Request")

project_text = st.text_area(
    "Paste project details",
    height=200,
    placeholder="""
Project: Website Redesign
Details: UI revamp, backend refactor, payment integration
Deadline: 2026-04-10
"""
)

run_button = st.button("🚀 Run BA Agent")

# -------------------------
# Run Agent
# -------------------------
if run_button:
    if not project_text.strip():
        st.warning("Please enter project details.")
    else:
        with st.spinner("Analyzing project..."):
            app = build_graph()

            state = {
                "project_text": project_text,
                "resources": load_dummy_resources()
            }

            result = app.invoke(state)

        st.success("Analysis Complete!")

        # -------------------------
        # Output Sections
        # -------------------------
        project = result.get("project", {})
        ticket = result.get("ticket", {})
        resources = result.get("resources", [])

        col1, col2 = st.columns(2)

        # ---- Ticket Info ----
        with col1:
            st.subheader("🎟️ Ticket Details")
            st.json(ticket)

        # ---- Project Info ----
        with col2:
            st.subheader("📌 Project Summary")
            st.write(f"**Title:** {project.get('title')}")
            st.write(f"**Status:** {project.get('status')}")
            st.write(f"**Complexity Score:** {project.get('complexity_score')}")
            st.write(f"**Assigned Resource:** {project.get('assigned_resource')}")

        # ---- Sprints ----
        st.subheader("🗓️ Sprint Plan")
        for sprint in project.get("sprints", []):
            with st.expander(f"Sprint {sprint['sprint']}"):
                st.write(f"**Start:** {sprint['start']}")
                st.write(f"**End:** {sprint['end']}")
                st.write("**Tasks:**")
                st.write(", ".join(sprint["tasks"]))

        # ---- Resource Status ----
        st.subheader("👥 Resource Availability")
        st.table([
            {
                "Name": r["name"],
                "Available": r["availability"],
                "Current Project": r["current_project"]
            }
            for r in resources
        ])
