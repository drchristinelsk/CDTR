import os
from dotenv import load_dotenv

load_dotenv()

def _require(key: str) -> str:
    val = os.getenv(key)
    if not val:
        raise EnvironmentError(f"Missing required environment variable: {key}")
    return val

GOOGLE_CLIENT_ID: str = _require("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET: str = _require("GOOGLE_CLIENT_SECRET")

GITHUB_TOKEN: str = _require("GITHUB_TOKEN")
GITHUB_REPO_OWNER: str = _require("GITHUB_REPO_OWNER")
GITHUB_REPO_NAME: str = _require("GITHUB_REPO_NAME")

REDIRECT_URI: str = os.getenv("STREAMLIT_REDIRECT_URI", "http://localhost:8501")

ALLOWED_EXTENSIONS: list[str] = ["py", "json", "txt", "md", "png", "jpg", "jpeg", "gif", "bmp", "webp"]
