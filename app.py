
import streamlit as st

from tools.architecture_prompt_builder import (
    generate_architecture_prompt
)
from site_analysis import SiteData, analyze_site
from environmental_analysis import (
    EnvironmentalData,
    generate_environmental_report
)
from space_planner import Space, generate_space_report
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
st.divider()

st.header("Site Analysis")
st.write("Generate a preliminary architectural site analysis.")

with st.form("site_analysis_form"):
    location = st.text_input("Site Location", "Example Site")

    area = st.number_input(
        "Site Area (m²)", min_value=1.0, value=600.0
    )

    length = st.number_input(
        "Site Length (m)", min_value=1.0, value=30.0
    )

    width = st.number_input(
        "Site Width (m)", min_value=1.0, value=20.0
    )

    orientation = st.selectbox(
        "Site Orientation",
        ["North", "South", "East", "West", "Northeast",
         "Northwest", "Southeast", "Southwest"]
    )

    road_access = st.selectbox(
        "Road Access",
        ["North side", "South side", "East side",
         "West side", "Multiple sides", "No direct access"]
    )

    climate = st.selectbox(
        "Climate",
        ["Temperate", "Hot and Dry", "Hot and Humid",
         "Cold", "Mediterranean"]
    )

    slope = st.selectbox(
        "Site Slope",
        ["Nearly flat", "Gentle slope", "Steep slope"]
    )

    surroundings = st.text_area(
        "Surrounding Context",
        "Residential buildings"
    )

    submitted = st.form_submit_button("Analyze Site")

if submitted:
    try:
        site = SiteData(
            location=location,
            area=area,
            length=length,
            width=width,
            orientation=orientation,
            road_access=road_access,
            climate=climate,
            slope=slope,
            surroundings=surroundings
        )

        result = analyze_site(site)

        st.subheader("Site Analysis Report")
        st.text_area("Analysis Result", result, height=450)

        st.download_button(
            "Download Site Analysis",
            data=result,
            file_name="archmind_site_analysis.txt",
            mime="text/plain"
        )

    except ValueError as error:
        st.error(str(error))
st.divider()

st.header("Environmental Analysis")

st.write(
    "Explore preliminary solar, wind, and climate "
    "strategies for your architectural project."
)

with st.form("environmental_analysis_form"):

    orientation = st.selectbox(
        "Building / Site Orientation",
        ["North", "South", "East", "West"]
    )

    climate = st.selectbox(
        "Climate",
        [
            "Temperate",
            "Hot and Dry",
            "Hot and Humid",
            "Cold",
            "Mediterranean"
        ]
    )

    prevailing_wind = st.selectbox(
        "Prevailing Wind Direction",
        [
            "North",
            "South",
            "East",
            "West",
            "Northeast",
            "Northwest",
            "Southeast",
            "Southwest",
            "Unknown"
        ]
    )

    environmental_submit = st.form_submit_button(
        "Generate Environmental Report"
    )

st.divider()

st.header("Architectural Space Planner")

st.write(
    "Create a preliminary architectural space program "
    "and calculate the total required area."
)

if "planned_spaces" not in st.session_state:
    st.session_state.planned_spaces = []

with st.form("space_planner_form"):

    space_name = st.text_input(
        "Space Name",
        placeholder="Example: Living Room"
    )

    category = st.selectbox(
        "Space Category",
        [
            "Living",
            "Private",
            "Public",
            "Service",
            "Circulation",
            "Recreation",
            "Other"
        ]
    )

    unit_area = st.number_input(
        "Area per Unit (m²)",
        min_value=0.1,
        value=20.0
    )

    quantity = st.number_input(
        "Number of Spaces",
        min_value=1,
        value=1,
        step=1
    )

    add_space = st.form_submit_button("Add Space")

if add_space:
    if space_name.strip():
        st.session_state.planned_spaces.append(
            Space(
                name=space_name.strip(),
                area=unit_area,
                quantity=int(quantity),
                category=category
            )
        )
        st.success(f"{space_name} added successfully.")
    else:
        st.warning("Please enter a space name.")

if st.session_state.planned_spaces:

    st.subheader("Space Program")

    report, results, total_area = generate_space_report(
        st.session_state.planned_spaces
    )

    st.dataframe(
        results,
        use_container_width=True
    )

    st.metric(
        "Total Program Area",
        f"{total_area:.2f} m²"
    )

    st.download_button(
        "Download Space Program",
        data=report,
        file_name="archmind_space_program.txt",
        mime="text/plain"
    )

    if st.button("Clear All Spaces"):
        st.session_state.planned_spaces = []
        st.rerun()

if environmental_submit:

    environmental_data = EnvironmentalData(
        orientation=orientation,
        climate=climate,
        prevailing_wind=prevailing_wind
    )

    environmental_report = generate_environmental_report(
        environmental_data
    )

    st.subheader("Environmental Report")

    st.text_area(
        "Analysis Results",
        environmental_report,
        height=400
    )

    st.download_button(
        "Download Environmental Report",
        data=environmental_report,
        file_name="archmind_environmental_analysis.txt",
        mime="text/plain"
    )
