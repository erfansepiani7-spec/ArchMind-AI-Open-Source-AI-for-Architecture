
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


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ArchMind AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #111318;
    color: #F2F2F2;
}

section[data-testid="stSidebar"] {
    background-color: #191C22;
}

.stSidebar {
    border-right: 1px solid #30343B;
}

h1, h2, h3 {
    color: #FFFFFF;
}

div[data-testid="stMetric"] {
    background-color: #20242C;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #343943;
}

.stButton button {
    border-radius: 8px;
    border: 1px solid #777777;
    background-color: #292D35;
    color: white;
}

.stButton button:hover {
    border-color: white;
    color: white;
}

div[data-testid="stForm"] {
    background-color: #191C22;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #30343B;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "planned_spaces" not in st.session_state:
    st.session_state.planned_spaces = []


# ---------------- SIDEBAR ----------------

st.sidebar.title("ARCHMIND AI")
st.sidebar.caption("OPEN-SOURCE ARCHITECTURE PLATFORM")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Prompt Builder",
        "Site Analysis",
        "Environmental Analysis",
        "Space Planner"
    ]
)

st.sidebar.divider()

st.sidebar.caption("VERSION 0.6")
st.sidebar.caption("Open-source architectural tools")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("ARCHMIND AI")
    st.subheader("Architectural Design Workspace")

    st.write(
        "An open-source platform for architectural "
        "design exploration, site assessment, "
        "environmental analysis and space planning."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Active Modules", "4")
    col2.metric("Platform Version", "0.6")
    col3.metric("API Cost", "$0")

    st.divider()

    st.header("Available Tools")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Architecture Prompt Builder")
        st.write(
            "Generate structured prompts for "
            "architectural design concepts."
        )

        st.markdown("### Site Analysis")
        st.write(
            "Create preliminary reports about "
            "site conditions and accessibility."
        )

    with col2:
        st.markdown("### Environmental Analysis")
        st.write(
            "Explore solar orientation, wind "
            "and climate design strategies."
        )

        st.markdown("### Space Planner")
        st.write(
            "Create architectural space programs "
            "and calculate total areas."
        )

    st.divider()

    st.subheader("Project Information")

    st.write(
        "ArchMind AI is an open-source initiative "
        "focused on AI-assisted architectural workflows."
    )

    st.info(
        "Select a tool from the sidebar to start working."
    )


# ---------------- PROMPT BUILDER ----------------

elif page == "Prompt Builder":

    st.title("Architecture Prompt Builder")

    st.write(
        "Generate structured architectural design prompts."
    )

    with st.form("prompt_builder_form"):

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

        prompt_submit = st.form_submit_button(
            "Generate Architecture Prompt"
        )

    if prompt_submit:

        result = generate_architecture_prompt(
            project_type,
            style,
            location,
            materials,
            goals
        )

        st.subheader("Generated Prompt")

        st.text_area(
            "Output",
            result,
            height=300
        )

        st.download_button(
            "Download Prompt",
            result,
            file_name="architecture_prompt.txt"
        )


# ---------------- SITE ANALYSIS ----------------

elif page == "Site Analysis":

    st.title("Site Analysis")

    st.write(
        "Generate a preliminary architectural site assessment."
    )

    with st.form("site_analysis_form"):

        location = st.text_input(
            "Site Location",
            "Example Site"
        )

        area = st.number_input(
            "Site Area (m²)",
            min_value=1.0,
            value=600.0
        )

        length = st.number_input(
            "Site Length (m)",
            min_value=1.0,
            value=30.0
        )

        width = st.number_input(
            "Site Width (m)",
            min_value=1.0,
            value=20.0
        )

        orientation = st.selectbox(
            "Site Orientation",
            [
                "North", "South", "East", "West",
                "Northeast", "Northwest",
                "Southeast", "Southwest"
            ]
        )

        road_access = st.selectbox(
            "Road Access",
            [
                "North side", "South side",
                "East side", "West side",
                "Multiple sides", "No direct access"
            ]
        )

        climate = st.selectbox(
            "Climate",
            [
                "Temperate", "Hot and Dry",
                "Hot and Humid", "Cold",
                "Mediterranean"
            ]
        )

        slope = st.selectbox(
            "Site Slope",
            [
                "Nearly flat",
                "Gentle slope",
                "Steep slope"
            ]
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

            st.text_area(
                "Analysis Result",
                result,
                height=450
            )

            st.download_button(
                "Download Site Analysis",
                data=result,
                file_name="archmind_site_analysis.txt",
                mime="text/plain"
            )

        except ValueError as error:
            st.error(str(error))


# ---------------- ENVIRONMENTAL ANALYSIS ----------------

elif page == "Environmental Analysis":

    st.title("Environmental Analysis")

    st.write(
        "Explore preliminary solar, wind and climate strategies."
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
                "North", "South", "East", "West",
                "Northeast", "Northwest",
                "Southeast", "Southwest",
                "Unknown"
            ]
        )

        environmental_submit = st.form_submit_button(
            "Generate Environmental Report"
        )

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


# ---------------- SPACE PLANNER ----------------

elif page == "Space Planner":

    st.title("Architectural Space Planner")

    st.write(
        "Create a preliminary architectural space program "
        "and calculate total required area."
    )

    with st.form("space_planner_form"):

        space_name = st.text_input(
            "Space Name",
            placeholder="Example: Living Room"
        )

        category = st.selectbox(
            "Space Category",
            [
                "Living", "Private", "Public",
                "Service", "Circulation",
                "Recreation", "Other"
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

            st.success(
                f"{space_name} added successfully."
            )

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


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "ARCHMIND AI | OPEN-SOURCE ARCHITECTURAL DESIGN TOOLS | VERSION 0.6"
)
