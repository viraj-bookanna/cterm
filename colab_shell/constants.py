"""Constants extracted from the Google Colab VS Code extension (v0.8.1)."""

from __future__ import annotations

from pathlib import Path

CLIENT_ID = (
    "1014160490159-cvot3bea7tgkp72a4m29h20d9ddo6bne.apps.googleusercontent.com"
)
CLIENT_SECRET = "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"

COLAB_API = "https://colab.research.google.com"
COLAB_GAPI = "https://colab.pa.googleapis.com"
TUNNEL_PREFIX = "/tun/m"

# Per-request headers the extension sends on every issueRequest call.
EXTENSION_VERSION = "0.8.1"
APP_NAME = "Cursor"
HDR_CLIENT_AGENT = ("X-Colab-Client-Agent", "vscode")
HDR_APP_NAME = "X-Colab-VS-Code-App-Name"
HDR_EXT_VERSION = "X-Colab-VS-Code-Extension-Version"
HDR_XSRF = "X-Goog-Colab-Token"  # xsrf token header for assign/unassign POST
HDR_PROXY_TOKEN = "X-Colab-Runtime-Proxy-Token"

SCOPES = [
    "email",
    "https://www.googleapis.com/auth/colaboratory",
    "profile",
]

TOKEN_DIR = Path.home() / ".cterm"
TOKEN_FILE = TOKEN_DIR / "token.json"

XSS_PREFIX = ")]}'\n"

# Baseline interval (seconds) between keep-alive pings. The on-VM daemon
# jitters this uniformly in ``[BASE * 0.5, BASE * 1.5]`` so pings don't
# land on a predictable cadence that Colab's idle detector can filter.
KEEP_ALIVE_INTERVAL = 15

# How often (seconds) the on-VM daemon re-fetches the runtime proxy token
# (which doubles as an editor-activity signal). Jittered 0.7x..1.3x.
PROXY_TOKEN_REFRESH_INTERVAL = 120

# How often (seconds) the on-VM daemon lists assignments as another
# activity signal. Jittered 0.7x..1.3x.
ASSIGNMENTS_PING_INTERVAL = 180

# Transport-drop reconnect policy: how many times to try reopening the
# session after it was established, and how long to wait between tries.
# Finite so a dead runtime or a long network outage doesn't loop forever.
MAX_RECONNECT_ATTEMPTS = 5
RECONNECT_BACKOFF_SECONDS = 3
