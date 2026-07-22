"""Launcher desktop per Obby — Corso a Ostacoli."""
import sys
from pathlib import Path

import webview


def html_path() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / "obby.html"
    return Path(__file__).resolve().parent / "obby.html"


def main() -> None:
    path = html_path()
    if not path.is_file():
        raise SystemExit(f"File non trovato: {path}")

    webview.create_window(
        "Obby — Corso a Ostacoli",
        path.as_uri(),
        width=1180,
        height=820,
        min_size=(800, 600),
    )
    webview.start()


if __name__ == "__main__":
    main()
