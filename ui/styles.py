"""
Custom Streamlit theme CSS for the Transaction Audit Analytics dashboard.

Injects the Inter font, strips default Streamlit chrome and applies the
light enterprise theme (primary #0F4C81, background #F5F7FA, text #1B2430).
"""

from __future__ import annotations

import streamlit as st

GOOGLE_FONTS_IMPORT = (
    "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');\n"
)

_CUSTOM_CSS = """
/* ── Base theme ─────────────────────────────────────────────────────────── */
html, body, .stApp {
    background-color: #F5F7FA;
    color: #1B2430;
    font-family: 'Inter', sans-serif;
}
.stApp {
    font-family: 'Inter', sans-serif;
}

/* ── Hide default Streamlit chrome (menu / deploy footer) ─────────────────── */
footer[data-testid="stFooter"],
.stDeployFooter,
.stAppDeployFooter,
div[data-testid="stAppDeployFooter"] {
    display: none !important;
}
div[data-testid="stAppHeader"] button[data-testid="stDeployButton"] {
    display: none !important;
}

/* ── Layout: centred, max width 1280px ───────────────────────────────────── */
.stApp > .block-container {
    max-width: 1280px;
    margin: 0 auto;
    padding-top: 1.75rem;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
}

/* ── Typography ──────────────────────────────────────────────────────────── */
.stMarkdown, .stText, p, span, div {
    font-family: 'Inter', sans-serif;
}
h1, h2, h3, h4, h5, h6 {
    font-family: 'Inter', sans-serif;
    color: #1B2430;
}

/* ── Tabs: clean underline style, no boxes ───────────────────────────────── */
.stTabs .stTabsList {
    background: transparent;
    border-bottom: 1px solid #E5E9F0;
    gap: 0;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #6C7A89 !important;
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    font-weight: 500;
    border-radius: 0 !important;
    border: none !important;
    box-shadow: none !important;
    padding: 12px 14px;
}
.stTabs [data-baseweb="tab"]:hover {
    color: #0F4C81 !important;
    background: transparent !important;
}
.stTabs [data-baseweb="tab"][aria-selected="true"] {
    background: transparent !important;
    color: #0F4C81 !important;
    border: none !important;
    border-bottom: 2px solid #0F4C81 !important;
    border-radius: 0 !important;
    font-weight: 700 !important;
}

/* ── Buttons: 8px radius ─────────────────────────────────────────────────── */
.stButton > button {
    background-color: #0F4C81 !important;
    color: #FFFFFF !important;
    border: 1px solid #0F4C81 !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.01em;
}
.stButton > button:hover {
    background-color: #0D3A61 !important;
    border-color: #0D3A61 !important;
    color: #FFFFFF !important;
}
.stButton > button:disabled {
    background-color: #C3CEDB !important;
    border-color: #C3CEDB !important;
    color: #F5F7FA !important;
}

/* ── Inputs: clean white boxes with 8px radius ──────────────────────────── */
.stTextInput > div,
.stTextArea > div,
.stSelectbox > div,
.stMultiselect > div,
.stNumberInput > div,
.stDateInput > div {
    background: #FFFFFF;
    border: 1px solid #C9D4E0;
    border-radius: 8px;
    color: #1B2430;
}
.stTextInput input,
.stTextArea input,
.stSelectbox input,
.stMultiselect input,
.stNumberInput input,
.stDateInput input {
    background: #FFFFFF;
    color: #1B2430;
    border: none;
    border-radius: 8px;
}
.stSelectbox > div,
.stMultiselect > div {
    min-height: 38px;
}

/* ── Sidebar ─────────────────────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5E9F0;
}
section[data-testid="stSidebar"] .stSelectbox > div,
section[data-testid="stSidebar"] .stMultiselect > div {
    background: #FFFFFF;
}

/* ── Dataframe: bordered card ────────────────────────────────────────────── */
.stDataFrame,
[data-testid="stDataFrame"] {
    border: 1px solid #E5E9F0;
    border-radius: 8px;
    background: #FFFFFF;
}

/* ── File uploader: bordered dropzone ─────────────────────────────────────── */
[data-testid="stFileUploader"],
.stFileUploader,
[data-testid="stFileDropzone"] {
    border: 1px dashed #9FB3C8;
    border-radius: 8px;
    background: #FFFFFF;
}

/* ── Alerts ───────────────────────────────────────────────────────────────── */
.stInfo, .stSuccess, .stWarning, .stError {
    border-radius: 8px;
}
"""

_STYLESHEET_READY = True


def inject_css() -> None:
    """Inject the Inter font and the custom enterprise stylesheet."""
    st.markdown(GOOGLE_FONTS_IMPORT + _CUSTOM_CSS, unsafe_allow_html=True)
