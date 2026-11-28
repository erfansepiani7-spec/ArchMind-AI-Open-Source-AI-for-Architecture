
import streamlit as st

from tools.architecture_prompt_builder import generate_architecture_prompt
from site_analysis import SiteData, analyze_site
from environmental_analysis import (
    EnvironmentalData,
    generate_environmental_report,
)
from space_planner import Space, generate_space_report


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ArchMind AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

.stApp {
    background-color: #111318;
    color: #F4F1EB;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ---------- SIDEBAR ---------- */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1B1F26, #111318);
    border-right: 1px solid #343943;
}

section[data-testid="stSidebar"] h1 {
    color: #C5A77A;
    font-size: 1.65rem;
    letter-spacing: 3px;
}

section[data-testid="stSidebar"] p {
    color: #AEB1B7;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #22262D;
    border: 1px solid #343943;
    border-radius: 10px;
    padding: 10px 13px;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #2C3139;
    border-color: #C5A77A;
}

/* ---------- HEADINGS ---------- */

h1, h2, h3 {
    color: #F4F1EB !important;
}

h1 {
    font-size: 2.5rem !important;
    font-weight: 700 !important;
    letter-spacing: -1px;
}

h2 {
    font-size: 1.65rem !important;
}

h3 {
    font-size: 1.2rem !important;
}

/* ---------- TEXT ---------- */

p, label, .stMarkdown {
    color: #C6C6C6;
}

/* ---------- INPUTS ---------- */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #20242C !important;
    color: #FFFFFF !important;
    border: 1px solid #3A404A !important;
    border-radius: 9px !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #20242C;
    border-color: #3A404A;
    border-radius: 9px;
}

/* ---------- BUTTONS ---------- */

.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: linear-gradient(135deg, #C5A77A, #A98A60);
    color: #171717 !important;
    border: none;
    border-radius: 9px;
    padding: 0.55rem 1.1rem;
    font-weight: 650;
    transition: 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover,
.stFormSubmitButton button:hover {
    background: #E0C69F;
    color: #111111 !important;
    transform: translateY(-2px);
}

/* ---------- METRICS ---------- */

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #252A32, #1B1F26);
    padding: 20px;
    border: 1px solid #373D47;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #B5B5B5;
}

div[data-testid="stMetricValue"] {
    color: #D7B98D;
}

/* ---------- FORMS ---------- */

div[data-testid="stForm"] {
    background: #191D24;
    border: 1px solid #343943;
    padding: 22px;
    border-radius: 15px;
}

/* ---------- DATAFRAMES ---------- */

div[data-testid="stDataFrame"] {
    border: 1px solid #343943;
    border-radius: 12px;
}

/* ---------- OTHER ---------- */

hr {
    border-color: #343943;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

.stDownloadButton {
    margin-top: 10px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "planned_spaces" not in st.session_state:
    st.session_state.planned_spaces = []


# =========================================================
# REUSABLE UI HELPERS
# =========================================================

def show_page_header(title, description):
    st.title(title)
    st.write(description)
    st.divider()


def show_download_button(label, data, filename):
    st.download_button(
        label=label,
        data=data,
        file_name=filename,
        mime="text/plain",
        use_container_width=False,
    )


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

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
        "Space Planner",
    ],
    key="main_navigation",
)

st.sidebar.divider()

st.sidebar.caption("VERSION 0.7")
st.sidebar.caption("Architectural Design Workspace")
st.sidebar.markdown("---")
st.sidebar.caption("Open-source project")


# =========================================================
# DASHBOARD
# =========================================================

if page == "Dashboard":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #292E36, #171A20);
        border: 1px solid #41454C;
        border-radius: 20px;
        padding: 45px 38px;
        margin-bottom: 28px;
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
            font-size: 43px;
            margin-top: 20px;
            margin-bottom: 12px;
            color: #F4F1EB;
        ">
            Design beyond boundaries.
        </h1>

        <p style="
            color: #B8B8B8;
            font-size: 16px;
            max-width: 680px;
            line-height: 1.8;
        ">
            An open-source architectural workspace for
            design exploration, environmental thinking,
            site assessment and spatial development.
        </p>

        <div style="
            color: #C5A77A;
            font-size: 11px;
            letter-spacing: 2px;
            margin-top: 25px;
        ">
            OPEN-SOURCE DESIGN STUDIO
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.subheader("Workspace Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Design Modules", "4")
    col2.metric("Platform Version", "0.7")
    col3.metric("External API Cost", "$0")

    st.divider()

    st.subheader("Explore Your Workspace")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div style="
            background: linear-gradient(145deg,#292E36,#1D2128);
            border: 1px solid #454A54;
            border-radius: 16px;
            padding: 25px;
            min-height: 175px;
            margin-bottom: 15px;
        ">
            <div style="font-size:28px;color:#C5A77A;">✦</div>
            <h3>Prompt Studio</h3>
            <p style="color:#B8B8B8;">
                Develop structured architectural design
                prompts and creative concepts.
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
            min-height: 175px;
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
            min-height: 175px;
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
            min-height: 175px;
        ">
            <div style="font-size:28px;color:#C5A77A;">▦</div>
            <h3>Space Planner</h3>
            <p style="color:#B8B8B8;">
                Organize spatial requirements and
                calculate preliminary areas.
            </p>
            <small style="color:#C5A77A;">
                SPATIAL PROGRAMMING
            </small>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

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


# =========================================================
# PROMPT BUILDER
# =========================================================

elif page == "Prompt Builder":

    show_page_header(
        "Architecture Prompt Builder",
        "Generate structured architectural design prompts.",
    )

    with st.form("prompt_builder_form"):

        project_type = st.selectbox(
            "Project Type",
            ["Residential", "Commercial", "Cultural", "Public"],
        )

        style = st.selectbox(
            "Architectural Style",
            ["Modern", "Minimalist", "Parametric", "Brutalist"],
        )

        location = st.text_input("Project Location")

        materials = st.text_input(
            "Main Materials",
            value="Concrete, Glass, Wood",
        )

        goals = st.text_area(
            "Design Goals",
            value="Sustainable and functional architecture",
        )

        prompt_submit = st.form_submit_button(
            "Generate Architecture Prompt",
        )

    if prompt_submit:

        try:
            result = generate_architecture_prompt(
                project_type,
                style,
                location,
                materials,
                goals,
            )

            st.subheader("Generated Prompt")

            st.text_area(
                "Output",
                value=result,
                height=300,
                key="generated_prompt_output",
            )

            show_download_button(
                "Download Prompt",
                result,
                "architecture_prompt.txt",
            )

        except Exception as error:
            st.error(f"Could not generate the prompt: {error}")


# =========================================================
# SITE ANALYSIS
# =========================================================

elif page == "Site Analysis":

    show_page_header(
        "Site Analysis",
        "Generate a preliminary architectural site assessment.",
    )

    with st.form("site_analysis_form"):

        location = st.text_input(
            "Site Location",
            value="Example Site",
        )

        area = st.number_input(
            "Site Area (m²)",
            min_value=1.0,
            value=600.0,
        )

        length = st.number_input(
            "Site Length (m)",
            min_value=1.0,
            value=30.0,
        )

        width = st.number_input(
            "Site Width (m)",
            min_value=1.0,
            value=20.0,
        )

        orientation = st.selectbox(
            "Site Orientation",
            [
                "North", "South", "East", "West",
                "Northeast", "Northwest",
                "Southeast", "Southwest",
            ],
        )

        road_access = st.selectbox(
            "Road Access",
            [
                "North side", "South side",
                "East side", "West side",
                "Multiple sides", "No direct access",
            ],
        )

        climate = st.selectbox(
            "Climate",
            [
                "Temperate", "Hot and Dry",
                "Hot and Humid", "Cold",
                "Mediterranean",
            ],
        )

        slope = st.selectbox(
            "Site Slope",
            [
                "Nearly flat",
                "Gentle slope",
                "Steep slope",
            ],
        )

        surroundings = st.text_area(
            "Surrounding Context",
            value="Residential buildings",
        )

        site_submit = st.form_submit_button("Analyze Site")

    if site_submit:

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
                surroundings=surroundings,
            )

            result = analyze_site(site)

            st.subheader("Site Analysis Report")

            st.text_area(
                "Analysis Result",
                value=result,
                height=450,
                key="site_analysis_output",
            )

            show_download_button(
                "Download Site Analysis",
                result,
                "archmind_site_analysis.txt",
            )

        except ValueError as error:
            st.error(str(error))

        except Exception as error:
            st.error(f"Site analysis failed: {error}")


# =========================================================
# ENVIRONMENTAL ANALYSIS
# =========================================================

elif page == "Environmental Analysis":

    show_page_header(
        "Environmental Analysis",
        "Explore preliminary solar, wind and climate strategies.",
    )

    with st.form("environmental_analysis_form"):

        orientation = st.selectbox(
            "Building / Site Orientation",
            ["North", "South", "East", "West"],
        )

        climate = st.selectbox(
            "Climate",
            [
                "Temperate",
                "Hot and Dry",
                "Hot and Humid",
                "Cold",
                "Mediterranean",
            ],
        )

        prevailing_wind = st.selectbox(
            "Prevailing Wind Direction",
            [
                "North", "South", "East", "West",
                "Northeast", "Northwest",
                "Southeast", "Southwest",
                "Unknown",
            ],
        )

        environmental_submit = st.form_submit_button(
            "Generate Environmental Report",
        )

    if environmental_submit:

        try:
            environmental_data = EnvironmentalData(
                orientation=orientation,
                climate=climate,
                prevailing_wind=prevailing_wind,
            )

            environmental_report = generate_environmental_report(
                environmental_data,
            )

            st.subheader("Environmental Report")

            st.text_area(
                "Analysis Results",
                value=environmental_report,
                height=400,
                key="environmental_report_output",
            )

            show_download_button(
                "Download Environmental Report",
                environmental_report,
                "archmind_environmental_analysis.txt",
            )

        except Exception as error:
            st.error(f"Environmental analysis failed: {error}")


# =========================================================
# SPACE PLANNER
# =========================================================

elif page == "Space Planner":

    show_page_header(
        "Architectural Space Planner",
        "Create a preliminary architectural space program "
        "and calculate total required area.",
    )

    with st.form("space_planner_form"):

        space_name = st.text_input(
            "Space Name",
            placeholder="Example: Living Room",
        )

        category = st.selectbox(
            "Space Category",
            [
                "Living", "Private", "Public",
                "Service", "Circulation",
                "Recreation", "Other",
            ],
        )

        unit_area = st.number_input(
            "Area per Unit (m²)",
            min_value=0.1,
            value=20.0,
        )

        quantity = st.number_input(
            "Number of Spaces",
            min_value=1,
            value=1,
            step=1,
        )

        add_space = st.form_submit_button("Add Space")

    if add_space:

        if space_name.strip():

            try:
                new_space = Space(
                    name=space_name.strip(),
                    area=unit_area,
                    quantity=int(quantity),
                    category=category,
                )

                st.session_state.planned_spaces.append(new_space)

                st.success(f"{space_name} added successfully.")

            except Exception as error:
                st.error(f"Could not add space: {error}")

        else:
            st.warning("Please enter a space name.")

    if st.session_state.planned_spaces:

        st.divider()

        st.subheader("Space Program")

        try:
            report, results, total_area = generate_space_report(
                st.session_state.planned_spaces,
            )

            st.dataframe(
                results,
                use_container_width=True,
            )

            st.metric(
                "Total Program Area",
                f"{total_area:.2f} m²",
            )

            show_download_button(
                "Download Space Program",
                report,
                "archmind_space_program.txt",
            )

            if st.button("Clear All Spaces"):

                st.session_state.planned_spaces = []
                st.rerun()

        except Exception as error:
            st.error(f"Could not generate the space report: {error}")

    else:
        st.info("No spaces added yet. Add your first space above.")


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="
    text-align: center;
    padding: 12px;
    color: #858991;
    font-size: 12px;
    letter-spacing: 1px;
">
    ARCHMIND AI · OPEN-SOURCE ARCHITECTURAL DESIGN TOOLS
    <br>
    VERSION 0.7
</div>
""", unsafe_allow_html=True)
