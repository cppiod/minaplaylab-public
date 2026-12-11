"""Copy only public website assets into dist for static hosting."""
from pathlib import Path
import shutil
from public_content import prepare
from luban_pages import generate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
DIRECTORIES = (
    "curriculum", "explorers-quiz", "explorers-quiz-2", "shared",
    "spelling-bee", "vocab-memory-game", "watery-planet-quiz", "luban-lock",
)
FILES = ("index.html", "avatarCreator.html", "backups.html", "minaMarket.html", "config.json")


def build():
    # Only remove the fixed output folder belonging to this checkout.
    if OUT.is_symlink() or (OUT.exists() and OUT.resolve() != ROOT.resolve() / "dist"):
        raise RuntimeError("Unexpected deployment output path")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for name in FILES:
        shutil.copy2(ROOT / name, OUT / name)
    for name in DIRECTORIES:
        shutil.copytree(ROOT / name, OUT / name,
                        ignore=shutil.ignore_patterns(".*", "__pycache__", "*.pyc"))
    generate(OUT / "luban-lock")
    prepare(OUT)
    print(f"Built {sum(p.is_file() for p in OUT.rglob('*'))} public files in dist/")


if __name__ == "__main__":
    build()
