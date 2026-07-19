from __future__ import annotations

import streamlit as st

from schemas.case import CaseCreate
from services.case_service import CaseService


def render_cases_page(service: CaseService) -> None:
    st.title("Cases")

    with st.form("create_case"):
        st.subheader("Create Case")

        case_number = st.text_input("Case Number")
        client_name = st.text_input("Client Name")
        status = st.selectbox(
            "Status",
            [
                "Open",
                "Pending",
                "Closed",
            ],
        )

        submitted = st.form_submit_button("Create")

        if submitted:
            try:
                service.create_case(
                    CaseCreate(
                        case_number=case_number.strip(),
                        client_name=client_name.strip(),
                        status=status,
                    )
                )

                st.success("Case created successfully.")
                st.rerun()

            except Exception as ex:
                st.error(str(ex))

    st.divider()

    st.subheader("All Cases")

    cases = service.list_cases()

    if not cases:
        st.info("No cases found.")
        return

    for case in cases:
        with st.expander(
            f"{case.case_number} - {case.client_name}"
        ):
            st.write(f"**Status:** {case.status}")
            st.write(f"**Client:** {case.client_name}")
            st.write(f"**Created:** {case.created_at}")
            st.write(f"**Updated:** {case.updated_at}")