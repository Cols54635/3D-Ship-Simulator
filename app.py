from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ORIGINAL_APP_URL = "https://woellertitanic-3d-simulation-fgfujwzfxd6na4wawswdlg.streamlit.app/"

st.set_page_config(
    page_title="Ocean Liner 3D Simulator",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove default Streamlit padding so the 3D scene fills the screen
st.markdown(
    """
    <style>
        .block-container { padding: 0rem; max-width: 100%; }
        header[data-testid="stHeader"] { background: transparent; }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("🚢 Ocean Liner 3D Simulator")
    st.write(
        "Titanic, Lusitania, Britannic and SS United States at true relative scale, "
        "six sinking scenarios, a dodge challenge (icebergs, torpedoes, mines), "
        "four skies, horn and SOS."
    )
    st.link_button("Compare with the original Titanic app", ORIGINAL_APP_URL)
    st.caption("Tip: click the 3D scene once so the keyboard shortcuts work (← → / A D to steer, H horn, S SOS).")

html_path = Path(__file__).parent / "ocean_liner_simulator.html"
components.html(html_path.read_text(encoding="utf-8"), height=760, scrolling=False)
