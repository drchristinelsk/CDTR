import streamlit as st
from config import ALLOWED_EXTENSIONS


def render_title():
    st.markdown(
        '<div class="cdtr-title">QUANTX SUBMISSIONS PORTAL</div>'
        '<div class="cdtr-subtitle">// CENTRALISED DEPLOYMENT &amp; TRADE RECONCILIATION //</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<hr class="neon-divider">', unsafe_allow_html=True)


def render_header(name: str, email: str, picture: str):
    img_tag = f'<img src="{picture}" alt="avatar">' if picture else ""
    st.markdown(
        f'<div class="user-pill">{img_tag}<span>{name or email}</span></div>',
        unsafe_allow_html=True,
    )


def render_login_page():
    st.markdown(
        """
        <style>
        .main .block-container {
            min-height: calc(100vh - 2rem);
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding-top: 1rem !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    render_title()
    st.markdown(
        '<p class="login-tagline">// AUTHENTICATE TO ACCESS THE SUBMISSION TERMINAL //</p>',
        unsafe_allow_html=True,
    )


def render_upload_form(version: int = 0) -> tuple[list, str]:
    st.markdown('<p class="section-label">[ 01 ] — Upload Files</p>', unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        label="Drop files here — .py  .json  .txt  .md  .png  .jpg  .gif  .webp",
        type=ALLOWED_EXTENSIONS,
        accept_multiple_files=True,
        key=f"cdtr_files_{version}",
    )

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    st.markdown('<p class="section-label">[ 02 ] — Remarks &amp; Links</p>', unsafe_allow_html=True)
    remarks = st.text_area(
        label="Enter any remarks, notes, or relevant links",
        placeholder="e.g. Strategy v2.1 — backtest results attached. Ref: https://...",
        height=140,
        key=f"cdtr_remarks_{version}",
        label_visibility="collapsed",
    )

    return uploaded_files or [], remarks


def render_submit_button() -> bool:
    st.markdown('<div class="submit-btn">', unsafe_allow_html=True)
    clicked = st.button(
        ">> SUBMIT TO QUANTX",
        use_container_width=True,
        key="cdtr_submit",
    )
    st.markdown("</div>", unsafe_allow_html=True)
    return clicked


def render_logout_button() -> bool:
    return st.button("DISCONNECT", key="cdtr_logout", use_container_width=True)


def render_success_banner(base_path: str, file_count: int):
    st.markdown(
        f"""
        <div class="success-banner">
            <h3>&#x2714; SUBMISSION ACCEPTED</h3>
            <p style="color:var(--text);margin:0 0 0.4rem 0;">
                <b>{file_count}</b> file(s) + remarks committed to:
            </p>
            <code>{base_path}</code>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_validation_error(msg: str):
    st.markdown(
        f'<div class="neon-card" style="border-color:var(--danger);box-shadow:0 0 12px rgba(255,48,96,0.3);">'
        f'<span style="color:var(--danger);">&#x26A0; {msg}</span></div>',
        unsafe_allow_html=True,
    )
