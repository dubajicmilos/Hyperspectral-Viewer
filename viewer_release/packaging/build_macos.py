"""Build and verify a standalone macOS TRPL Viewer archive."""

import argparse
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile


def build_viewer(source, version, arch):
    output = source / "dist"
    output.mkdir(exist_ok=True)
    filename = f"TRPL-Viewer-{version}-macos-{arch}.zip"
    with tempfile.TemporaryDirectory(prefix=".macos-build-", dir=output) as temp:
        work = Path(temp)
        bundled = work / "bundled"
        subprocess.run(
            [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
             "--distpath", bundled, "--workpath", work / "build",
             source / "viewer_release/packaging/viewer.spec"],
            env={**os.environ, "TRPL_VIEWER_BUILD_VERSION": version},
            cwd=source,
            check=True,
        )

        archive = work / filename
        app = "TRPL Viewer.app"
        # Preserve the app's executable permissions, framework symlinks and metadata.
        subprocess.run(
            ["/usr/bin/ditto", "-c", "-k", "--sequesterRsrc", "--keepParent", bundled / app, archive],
            check=True,
        )
        extracted = work / "extracted"
        subprocess.run(["/usr/bin/ditto", "-x", "-k", archive, extracted], check=True)
        verify_app(extracted / app, version, arch)
        archive.replace(output / filename)
    print(f"Built and verified {output / filename}")


def verify_app(app, version, arch):
    executable = app / "Contents/MacOS/TRPL-Viewer"
    actual_arch = subprocess.check_output(["/usr/bin/lipo", "-archs", executable], text=True).strip()
    if actual_arch != arch:
        raise RuntimeError(f"Expected a {arch} executable, found {actual_arch}.")
    subprocess.run(["/usr/bin/codesign", "--verify", "--deep", "--strict", app], check=True)

    with tempfile.TemporaryDirectory(prefix="trpl-viewer-check-") as temp:
        folder = Path(temp)
        marker = folder / "result.json"
        # Exercise the archived app without the build Python, Tcl/Tk or Qt environment.
        env = {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "HOME": str(Path.home()), "TMPDIR": temp}
        result = subprocess.run(
            [executable, "--smoke-test", marker], cwd=folder, env=env, timeout=180,
        )
        report = json.loads(marker.read_text(encoding="utf-8")) if marker.is_file() else {}
        if result.returncode or report.get("status") != "passed" or (
            report.get("version") != version or report.get("frozen") is not True
        ):
            raise RuntimeError(f"Viewer smoke test exited with {result.returncode}: {report}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Release version (major.minor.patch)")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", args.version):
        parser.error("Specify a release version in major.minor.patch form.")
    arch = platform.machine()
    if sys.platform != "darwin" or arch not in {"arm64", "x86_64"}:
        parser.error("Build with arm64 or x86_64 Python on macOS.")
    source = Path(__file__).resolve().parents[2]
    if not (source / ".viewer-export").is_file() or (source / "hsapp/__main__.py").exists():
        parser.error("Build from the exported viewer source tree.")
    build_viewer(source, args.version, arch)


if __name__ == "__main__":
    main()
