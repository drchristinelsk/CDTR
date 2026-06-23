import streamlit as st

st.set_page_config(
    page_title="CDTR | QuantX Submission Portal",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed",
)

from ui.theme import inject_cyberpunk_css
from ui.components import (
    render_title,
    render_header,
    render_login_page,
    render_upload_form,
    render_submit_button,
    render_logout_button,
    render_success_banner,
    render_validation_error,
)
from auth.google_auth import render_login_button, is_authenticated, get_user, logout
from github_handler.uploader import GithubUploader

inject_cyberpunk_css()

if not is_authenticated():
    render_login_page()
    just_logged_in = render_login_button()
    if just_logged_in:
        st.rerun()
else:
    user = get_user()
    email = user["email"]
    name = user.get("name", email)
    picture = user.get("picture", "")

    st.session_state.setdefault("cdtr_last_submission", None)
    st.session_state.setdefault("cdtr_form_version", 0)

    render_title()
    col_user, col_btn = st.columns([3, 1])
    with col_user:
        render_header(name, email, picture)
    with col_btn:
        if render_logout_button():
            st.session_state.cdtr_last_submission = None
            logout()
            st.rerun()

    uploaded_files, remarks = render_upload_form(st.session_state.cdtr_form_version)

    if render_submit_button():
        st.session_state.cdtr_last_submission = None
        if not uploaded_files:
            render_validation_error("Please upload at least one file before submitting.")
        else:
            with st.spinner("TRANSMITTING TO QUANTX..."):
                try:
                    uploader = GithubUploader()
                    base_path = uploader.upload_submission(email, uploaded_files, remarks)
                    st.session_state.cdtr_last_submission = {
                        "base_path": base_path,
                        "file_count": len(uploaded_files),
                    }
                    st.session_state.cdtr_form_version += 1
                    st.rerun()
                except Exception as exc:
                    render_validation_error(f"Submission failed: {exc}")

    if st.session_state.cdtr_last_submission:
        info = st.session_state.cdtr_last_submission
        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
        render_success_banner(info["base_path"], info["file_count"])
        _, col_close, _ = st.columns([2, 1, 2])
        with col_close:
            if st.button("[ CLOSE ]", key="cdtr_close_banner", use_container_width=True):
                st.session_state.cdtr_last_submission = None
                st.rerun()
