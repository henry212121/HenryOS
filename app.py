# app.py

from __future__ import annotations

import streamlit as st

from config.settings import get_settings
from database.session import initialize_database


def configure_page() -> None:
    st.set_page_config(
        page_title="HenryOS v0.2",
        page_icon="🛰️",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def render_home() -> None:
    settings = get_settings()

    st.title(settings.app_name)
    st.caption(f"Version {settings.app_version}")

    st.success("HenryOS initialized successfully.")

    st.markdown("## System Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Environment", settings.environment)

    with col2:
        st.metric("Database", settings.database_url)


def main() -> None:
    configure_page()
    initialize_database()
    render_home()


if __name__ == "__main__":
    main()