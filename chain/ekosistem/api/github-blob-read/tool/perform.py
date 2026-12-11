import hashlib
import urllib.error
import urllib.request

API = "https://api.github.com"
MAX_BYTES = 200000
TIMEOUT_S = 8


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def perform(request):
    owner, repo, sha = request["owner"], request["repo"], request["blob_sha"]
    if repo in (".", ".."):
        raise ValueError("invalid repo")
    url = f"{API}/repos/{owner}/{repo}/git/blobs/{sha}"
    call = urllib.request.Request(url, headers={"Accept": "application/vnd.github.raw",
                                                 "User-Agent": "skillpack-github-blob-read/0.1.0"})
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(call, timeout=TIMEOUT_S) as response:
            status = response.status
            body = response.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        exc.close()
        return {"status": exc.code, "content_text": None}
    if status != 200 or len(body) > MAX_BYTES:
        raise RuntimeError("unexpected response")
    if hashlib.sha1(b"blob %d\0" % len(body) + body).hexdigest() != sha:
        raise RuntimeError("blob mismatch")
    try:
        text = body.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RuntimeError("not utf-8") from exc
    return {"status": 200, "content_text": text}
