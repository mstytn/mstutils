import re
import shutil
import subprocess
import sys
from pathlib import Path


def bump_version(bump_type: str = "patch") -> str:
    """Increments the semantic version in pyproject.toml and returns the new version."""
    pyproject_path = Path("pyproject.toml")
    content = pyproject_path.read_text(encoding="utf-8")

    # Match the version string inside pyproject.toml
    match = re.search(r'^version\s*=\s*"(\d+)\.(\d+)\.(\d+)"', content, re.MULTILINE)
    if not match:
        raise ValueError("Could not find a valid semantic version in pyproject.toml")

    major, minor, patch = map(int, match.groups())

    if bump_type == "major":
        major, minor, patch = major + 1, 0, 0
    elif bump_type == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1

    new_version = f"{major}.{minor}.{patch}"
    updated_content = re.sub(
        r'^version\s*=\s*"\d+\.\d+\.\d+"',
        f'version = "{new_version}"',
        content,
        count=1,
        flags=re.MULTILINE,
    )
    pyproject_path.write_text(updated_content, encoding="utf-8")
    return new_version


def main() -> None:
    # Default to patch bump (e.g., 0.1.0 -> 0.1.1) unless 'minor' or 'major' is passed
    bump_type = sys.argv[1] if len(sys.argv) > 1 else "patch"
    if bump_type not in {"patch", "minor", "major"}:
        print("Usage: python publish.py [patch|minor|major]")
        sys.exit(1)

    new_version = bump_version(bump_type)
    print(f"Bumped version to {new_version}")

    # Remove old build artifacts if dist/ exists
    dist_dir = Path("dist")
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
        print("Cleaned dist/ directory")

    # Build and publish using uv
    subprocess.run(["uv", "build"], check=True)
    subprocess.run(["uv", "publish"], check=True)
    print(f"Successfully published mstutils {new_version} to PyPI!")


if __name__ == "__main__":
    main()