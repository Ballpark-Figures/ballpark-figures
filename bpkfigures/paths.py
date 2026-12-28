"""Where the umbrella and its repos are, wherever the calling repo sits.

Since 2026-12-28 a video can be at the umbrella's top level (in progress), in
`finished/` or in `not-started/`, so a path built by climbing a fixed number of
folders (`Path(__file__).parents[4] / "analytics"`) breaks when its repo moves.
Use these instead:

    from bpkfigures.paths import UMBRELLA, repo
    repo("analytics") / ".env"
    UMBRELLA / "logos" / "logo.py"

The folder list mirrors dotclaude's repo-layout.sh (the private tooling that moves
repos); bpkfigures cannot depend on that repo, so it searches the three places.
"""
from pathlib import Path

UMBRELLA = Path(__file__).resolve().parent.parent   # bpkfigures/ sits in the umbrella
FOLDERS = ("", "finished", "not-started")


def repo(name: str) -> Path:
    """The repo called `name`, in whichever folder it is. When it is in none of them,
    the top-level path, so the caller's "not found" error names a sensible place."""
    for folder in FOLDERS:
        path = UMBRELLA / folder / name if folder else UMBRELLA / name
        if path.is_dir():
            return path
    return UMBRELLA / name
