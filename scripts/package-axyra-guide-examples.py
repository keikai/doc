#!/usr/bin/env python3
"""Package reviewed Axyra article sources, inputs, and reference outputs.

Sources live in the sibling axyra-sheets-examples repository's java/guide-projects/.
Run the examples and refresh expected/ first. Include recorded AI-session logs,
but never local build outputs, dependency caches, credentials, or arbitrary files.
"""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_ROOT = ROOT.parent / "axyra-sheets-examples" / "java" / "guide-projects"
PROJECTS = ("calculate-formulas", "create-charts", "format-cells", "template-report", "poi-migration")
ALLOWED_SUFFIXES = {".java", ".xml", ".md", ".xlsx", ".txt", ".tsv", ".png", ".json", ".svg", ".pdf"}


def package(project: str, examples_root: Path = EXAMPLES_ROOT) -> None:
    source = examples_root / project
    if not source.is_dir():
        raise SystemExit(f"Missing example project: {source}")
    output = ROOT / "_drafts" / project / f"{project}-examples.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    files = []
    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        if not path.is_file() or any(p in {"target", "output"} for p in relative.parts):
            continue
        if path.suffix not in ALLOWED_SUFFIXES:
            continue
        if len(relative.parts) == 1 and path.suffix in {".xlsx", ".png", ".pdf"}:
            continue
        files.append(path)
    if not any("expected" in path.parts for path in files):
        raise SystemExit(f"Missing verified reference output for {project}")
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            name = str(Path(project) / path.relative_to(source))
            info = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"{output}: {len(files)} files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--examples-root", type=Path, default=EXAMPLES_ROOT,
                        help="Directory containing the independent guide projects")
    parser.add_argument("--projects", "--groups", dest="projects", nargs="+", choices=PROJECTS, default=PROJECTS)
    args = parser.parse_args()
    for project in args.projects:
        package(project, args.examples_root)
