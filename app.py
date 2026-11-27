
import streamlit as st

from tools.architecture_prompt_builder import (
    generate_architecture_prompt
)

st.set_page_config(
    page_title="ArchMind AI",
    page_icon="🏛️",
    layout="wide"
)

st.title("ArchMind AI")
st.subheader("Open-Source AI for Architecture")

st.write(
    "An AI-powered workspace for architectural "
    "design and creative exploration."
)

st.divider()

st.header("Architecture Prompt Builder")

project_type = st.selectbox(
    "Project Type",
    ["Residential", "Commercial", "Cultural", "Public"]
)

style = st.selectbox(
    "Architectural Style",
    ["Modern", "Minimalist", "Parametric", "Brutalist"]
)

location = st.text_input("Project Location")

materials = st.text_input(
    "Main Materials",
    "Concrete, Glass, Wood"
)

goals = st.text_area(
    "Design Goals",
    "Sustainable and functional architecture"
)

if st.button("Generate Architecture Prompt"):
    result = generate_architecture_prompt(
        project_type,
        style,
        location,
        materials,
        goals
    )

    st.subheader("Generated Prompt")
    st.text_area("Output", result, height=300)
    st.download_button(
        "Download Prompt",
        result,
        file_name="architecture_prompt.txt"
    )

st.divider()
st.caption("ArchMind AI | Open Source Project")
