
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

# ---------------- PREMIUM DESIGN SYSTEM ----------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #111318;
    color: #F4F1EB;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

/* Main content spacing */
.block-container {
    max-width: 1450px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #191C22, #111318);
    border-right: 1px solid #30343B;
}

section[data-testid="stSidebar"] h1 {
    color: #C5A77A;
    font-size: 1.65rem;
    letter-spacing: 3px;
}

section[data-testid="stSidebar"] p {
    color: #A7A7A7;
}

/* Navigation */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 9px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #22262D;
    border: 1px solid #343943;
    border-radius: 10px;
    padding: 11px 14px;
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    border-color: #C5A77A;
    background: #2B2F36;
}

/* Headings */
h1 {
    color: #F4F1EB !important;
    font-size: 2.7rem !important;
    font-weight: 700 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #E8E2D8 !important;
}

/* Text */
p, label {
    color: #C6C6C6;
}

/* Dividers */
hr {
    border-color: #343943;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #20242C !important;
    color: #FFFFFF !important;
    border: 1px solid #3A404A !important;
    border-radius: 9px !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] > div {
    background: #20242C;
    border-color: #3A404A;
    border-radius: 9px;
}

/* Buttons */
.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: linear-gradient(135deg, #C5A77A, #A98A60);
    color: #171717 !important;
    border: none;
    border-radius: 9px;
    padding: 0.55rem 1.1rem;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover,
.stFormSubmitButton button:hover {
    background: #E0C69F;
    border: none;
    transform: translateY(-2px);
}

/* Metrics */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #252A32, #1B1F26);
    padding: 22px;
    border: 1px solid #373D47;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #B5B5B5;
}

div[data-testid="stMetricValue"] {
    color: #D7B98D;
}

/* Forms and dataframes */
div[data-testid="stForm"] {
    background: #191D24;
    border: 1px solid #343943;
    padding: 22px;
    border-radius: 15px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #343943;
    border-radius: 12px;
}

/* Download buttons */
.stDownloadButton {
    margin-top: 12px;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */
footer {
    visibility: hidden;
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

# ---------------- PREMIUM DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #252A31, #171A20);
        border: 1px solid #41454C;
        border-radius: 20px;
        padding: 42px 36px;
        margin-bottom: 30px;
    ">
        <div style="
            color: #C5A77A;
            font-size: 12px;
            letter-spacing: 4px;
            font-weight: 700;
        ">
            ARCHITECTURE · TECHNOLOGY · CREATIVITY
        </div>

        <h1 style="
            font-size: 46px;
            margin-top: 18px;
            margin-bottom: 10px;
            color: #F4F1EB;
        ">
            Design beyond boundaries.
        </h1>

        <p style="
            color: #B8B8B8;
            font-size: 16px;
            max-width: 650px;
            line-height: 1.8;
        ">
            An open-source architectural workspace
            for design exploration, environmental
            thinking and spatial development.
        </p>

        <div style="
            color: #C5A77A;
            font-size: 11px;
            letter-spacing: 2px;
            margin-top: 24px;
        ">
            OPEN-SOURCE DESIGN STUDIO
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Workspace Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Design Modules", "4")
    col2.metric("Platform Version", "0.7")
    col3.metric("External API Cost", "$0")

    st.markdown("---")

    st.markdown("## Explore Your Workspace")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="
            background: linear-gradient(145deg,#292E36,#1D2128);
            border: 1px solid #454A54;
            border-radius: 16px;
            padding: 25px;
            min-height: 160px;
            margin-bottom: 15px;
        ">
            <div style="font-size:28px;color:#C5A77A;">✦</div>
            <h3>Prompt Studio</h3>
            <p style="color:#B8B8B8;">
                Develop structured architectural
                design prompts and creative concepts.
            </p>
            <small style="color:#C5A77A;">
                DESIGN GENERATION
            </small>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="
            background: linear-gradient(145deg,#292E36,#1D2128);
            border: 1px solid #454A54;
            border-radius: 16px;
            padding: 25px;
            min-height: 160px;
        ">
            <div style="font-size:28px;color:#C5A77A;">⌖</div>
            <h3>Site Intelligence</h3>
            <p style="color:#B8B8B8;">
                Explore preliminary site conditions,
                access and design considerations.
            </p>
            <small style="color:#C5A77A;">
                SITE ASSESSMENT
            </small>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background: linear-gradient(145deg,#292E36,#1D2128);
            border: 1px solid #454A54;
            border-radius: 16px;
            padding: 25px;
            min-height: 160px;
            margin-bottom: 15px;
        ">
            <div style="font-size:28px;color:#C5A77A;">☼</div>
            <h3>Environmental Studio</h3>
            <p style="color:#B8B8B8;">
                Explore solar orientation, wind
                and climate-responsive strategies.
            </p>
            <small style="color:#C5A77A;">
                ENVIRONMENTAL DESIGN
            </small>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="
            background: linear-gradient(145deg,#292E36,#1D2128);
            border: 1px solid #454A54;
            border-radius: 16px;
            padding: 25px;
            min-height: 160px;
        ">
            <div style="font-size:28px;color:#C5A77A;">▦</div>
            <h3>Space Planner</h3>
            <p style="color:#B8B8B8;">
                Organize spatial requirements
                and calculate preliminary areas.
            </p>
            <small style="color:#C5A77A;">
                SPATIAL PROGRAMMING
            </small>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div style="
        padding: 25px;
        border-left: 3px solid #C5A77A;
        background: #1D2128;
        border-radius: 5px 12px 12px 5px;
    ">
        <h3>Our Vision</h3>
        <p style="color:#B8B8B8;line-height:1.8;">
            Making architectural exploration more accessible
            through open-source software, computational
            design and intelligent workflows.
        </p>
    </div>
    """, unsafe_allow_html=True)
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
