from __future__ import annotations

import streamlit as st

from config.settings import get_settings
from database.session import SessionLocal, initialize_database
from services.case_service import CaseService
from ui.cases import render_cases_page
from ui.dashboard import render_dashboard


def configure_page() ->None:
    st.set_page_config(
        page_title="HenryOS v0.2",
        page_icon="🛰️",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def main() -> None:
    configure_page()
    initialize_database()

    settings = get_settings()

    session = SessionLocal()
    service = CaseService(session)

    try:
        st.sidebar.title(settings.app_name)

        page = st.sidebar.radio(
            "Navigation",
            [
                "Dashboard",
                "Cases",
            ],
        )

        if page == "Dashboard":
            render_dashboard(service)

        elif page == "Cases":
            render_cases_page(service)

    finally:
        session.close()


if __name__ == "__main__":
    main()