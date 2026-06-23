import streamlit as st
from streamlit_oauth import OAuth2Component
import requests
from config import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, REDIRECT_URI

_AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/v2/auth"
_TOKEN_URL = "https://oauth2.googleapis.com/token"
_REFRESH_URL = "https://oauth2.googleapis.com/token"
_REVOKE_URL = "https://oauth2.googleapis.com/revoke"
_USERINFO_URL = "https://www.googleapis.com/oauth2/v3/userinfo"

_SCOPE = "openid email profile"

_SESSION_KEY = "cdtr_user"


def _oauth_component() -> OAuth2Component:
    return OAuth2Component(
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
        authorize_endpoint=_AUTHORIZE_URL,
        token_endpoint=_TOKEN_URL,
        refresh_token_endpoint=_REFRESH_URL,
        revoke_token_endpoint=_REVOKE_URL,
    )


def render_login_button() -> bool:
    """Render the Google login button. Returns True if login just completed."""
    oauth = _oauth_component()
    _, col, _ = st.columns([1, 2, 1])
    with col:
        result = oauth.authorize_button(
            name="Login with Google",
            redirect_uri=REDIRECT_URI,
            scope=_SCOPE,
            key="google_oauth",
            extras_params={"prompt": "consent", "access_type": "offline"},
            use_container_width=True,
            icon="https://www.google.com/favicon.ico",
        )
    if result and "token" in result:
        token = result["token"]
        access_token = token.get("access_token")
        if access_token:
            resp = requests.get(
                _USERINFO_URL,
                headers={"Authorization": f"Bearer {access_token}"},
                timeout=10,
            )
            resp.raise_for_status()
            info = resp.json()
            st.session_state[_SESSION_KEY] = {
                "email": info.get("email", ""),
                "name": info.get("name", ""),
                "picture": info.get("picture", ""),
                "access_token": access_token,
            }
            return True
    return False


def is_authenticated() -> bool:
    return _SESSION_KEY in st.session_state and bool(
        st.session_state[_SESSION_KEY].get("email")
    )


def get_user() -> dict:
    return st.session_state.get(_SESSION_KEY, {})


def logout():
    st.session_state.pop(_SESSION_KEY, None)
