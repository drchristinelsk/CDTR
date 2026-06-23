import base64
from github import Github, GithubException
from config import GITHUB_TOKEN, GITHUB_REPO_OWNER, GITHUB_REPO_NAME
from utils.helpers import sanitize_email, get_timestamp, build_remarks_content


class GithubUploader:
    def __init__(self):
        g = Github(GITHUB_TOKEN)
        self._repo = g.get_repo(f"{GITHUB_REPO_OWNER}/{GITHUB_REPO_NAME}")

    def upload_submission(
        self,
        email: str,
        uploaded_files: list,
        remarks: str,
    ) -> str:
        """
        Push all uploaded files + remarks.txt into a timestamped user folder.
        Returns the base path created in the repo.
        """
        timestamp = get_timestamp()
        folder = f"submissions/{sanitize_email(email)}/{timestamp}"
        filenames = [f.name for f in uploaded_files]

        for uf in uploaded_files:
            uf.seek(0)
            raw = uf.read()
            content = base64.b64encode(raw).decode()
            path = f"{folder}/{uf.name}"
            self._create_or_update(
                path=path,
                content_b64=content,
                message=f"CDTR: {email} — {uf.name}",
                binary=True,
            )

        remarks_text = build_remarks_content(email, remarks, timestamp, filenames)
        remarks_b64 = base64.b64encode(remarks_text.encode()).decode()
        self._create_or_update(
            path=f"{folder}/remarks.txt",
            content_b64=remarks_b64,
            message=f"CDTR: {email} — remarks",
            binary=False,
        )

        return folder

    def _create_or_update(
        self,
        path: str,
        content_b64: str,
        message: str,
        binary: bool,
    ):
        try:
            existing = self._repo.get_contents(path)
            self._repo.update_file(
                path=path,
                message=message,
                content=base64.b64decode(content_b64),
                sha=existing.sha,
            )
        except GithubException as exc:
            if exc.status == 404:
                self._repo.create_file(
                    path=path,
                    message=message,
                    content=base64.b64decode(content_b64),
                )
            else:
                raise
