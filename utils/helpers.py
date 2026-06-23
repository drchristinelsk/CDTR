import re
from datetime import datetime, timezone


def sanitize_email(email: str) -> str:
    """john.doe+tag@gmail.com → john_doe_tag_gmail_com"""
    return re.sub(r"[.@+]", "_", email.lower())


def get_timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")


def build_remarks_content(
    email: str,
    remarks: str,
    timestamp: str,
    filenames: list[str],
) -> str:
    files_str = ", ".join(filenames) if filenames else "(none)"
    ts_display = timestamp.replace("_", " ").replace("-", "-")
    return (
        "CDTR Submission\n"
        "===============\n"
        f"Submitted by : {email}\n"
        f"Timestamp    : {ts_display} UTC\n"
        f"Files        : {files_str}\n"
        "\n"
        "--- Remarks ---\n"
        f"{remarks.strip() if remarks.strip() else '(no remarks provided)'}\n"
    )
