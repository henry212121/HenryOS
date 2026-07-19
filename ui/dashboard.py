from __future__ import annotations

import streamlit as st

from services.case_service import CaseService


def render_dashboard(service: CaseService) -> None:
    st.title("Dashboard")

    cases = service.list_cases()

    st.metric(
        label="Total Cases",
        value=len(cases),
    )

    if cases:
        st.subheader("Recently Created")

        recent = sorted(
            cases,
            key=lambda c: c.created_at,
            reverse=True,
        )[:5]

        for case in recent:
            st.write(
                f"**{case.case_number}** — "
                f"{case.client_name} "
                f"({case.status})"
            )
    else:
        st.info("No cases have been created.")