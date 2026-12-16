from pathlib import Path

import streamlit as st


def apply_workspace_theme() -> None:
    stylesheet = Path(__file__).with_name("workspace.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{stylesheet}</style>", unsafe_allow_html=True)


def render_chat_welcome() -> None:
    st.markdown(
        '<section class="welcome-panel">'
        '<div class="eyebrow">YOUR CLAIMS KNOWLEDGE, CONNECTED</div>'
        '<h2>A little clarity. A better decision.</h2>'
        '<p>Explore policy coverage, navigate procedures, and learn from past claims. '
        'Every answer starts with your trusted sources.</p></section>',
        unsafe_allow_html=True,
    )
    for column, title, description in zip(
        st.columns(3),
        ("Policy coverage", "Claims procedures", "Historical insights"),
        (
            "Understand exclusions, benefits, and the details that matter.",
            "Find the right next step in your claims handling workflow.",
            "Explore previous claims to inform your assessment.",
        ),
        strict=True,
    ):
        with column:
            with st.container(border=True):
                st.markdown(f"#### {title}")
                st.caption(description)
