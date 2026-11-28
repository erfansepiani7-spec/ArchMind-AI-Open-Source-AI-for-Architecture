
st.set_page_config(
    page_title="ArchMind AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp {
    background-color: #111318;
    color: #F2F2F2;
}

section[data-testid="stSidebar"] {
    background-color: #191C22;
}

h1, h2, h3 {
    color: #FFFFFF;
}

div[data-testid="stMetric"] {
    background-color: #222630;
    padding: 16px;
    border-radius: 12px;
}

.stButton button {
    border-radius: 8px;
    border: 1px solid #777;
}
</style>
""", unsafe_allow_html=True)

st.title("ARCHMIND AI")
st.caption("OPEN-SOURCE AI FOR ARCHITECTURE")

st.markdown("---")

st.sidebar.title("ARCHMIND AI")
st.sidebar.caption("Architectural Design Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Site Analysis",
        "Environmental Analysis",
        "Space Planner"
    ]
)
