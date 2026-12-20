#! /usr/bin/env python3

import argparse
import re
from pathlib import Path


TITLE_PATTERN = re.compile(r"\\def\s*\\Title\s*\{")
DTD_PATTERN = re.compile(r"dtd\d{3}\.pp")
MAKE_DOCS_PATTERN = re.compile(r"^\s*HOLSMLDOCS[012]\s*(?:\+=|=)\s*(.*)$")
MAKE_DEPENDENCY_PATTERN = re.compile(r"^\s*((?:dtd|imp)\d{3}\.ldd\d?):\s*(.*)$")
DOC_PATTERN = re.compile(r"\b(?:dtd|imp)\d{3}\.pp\b")


def extract_title(path: Path) -> str | None:
    with path.open("r", encoding="utf-8") as source:
        text = source.read()

    match = TITLE_PATTERN.search(text)
    if match is None:
        return None

    start = match.end()
    depth = 1
    end = start
    while end < len(text):
        char = text[end]
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[start:end].strip()
        end += 1

    return None


def markdown_title(title: str) -> str:
    return title.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def compilation_order(directory: Path) -> list[str]:
    makefile = directory / "hol.mkf"
    documents = []
    dependencies = {}

    with makefile.open("r", encoding="utf-8") as source:
        for line in source:
            line_without_comment = line.split("#", 1)[0]
            docs_match = MAKE_DOCS_PATTERN.match(line_without_comment)
            if docs_match:
                documents.extend(DOC_PATTERN.findall(docs_match.group(1)))
                continue

            dependency_match = MAKE_DEPENDENCY_PATTERN.match(line_without_comment)
            if dependency_match:
                dependencies[dependency_match.group(1)] = dependency_match.group(2).split()

    if not documents:
        raise ValueError(f"no HOLSMLDOCS entries found in {makefile}")

    sources_by_target = {}
    for document in documents:
        target = document[:-3] + ".ldd"
        if document in ("dtd108.pp", "imp108.pp"):
            target = document[:-3] + ".ldd0"
        sources_by_target[target] = document

    compiled_targets = {"dtd108.ldd0", "imp108.ldd0"}
    compiled_sources = ["dtd108.pp", "imp108.pp"]
    visiting = set()

    def compile_target(target: str) -> None:
        if target in compiled_targets:
            return
        if target in visiting:
            raise ValueError(f"cycle in HOL compilation dependencies at {target}")

        visiting.add(target)
        for prerequisite in dependencies.get(target, []):
            if prerequisite in sources_by_target:
                compile_target(prerequisite)
        visiting.remove(target)

        source = sources_by_target.get(target)
        if source is None:
            raise ValueError(f"no source document found for make target {target}")
        compiled_targets.add(target)
        compiled_sources.append(source)

    for document in documents:
        target = document[:-3] + ".ldd"
        if document not in ("dtd108.pp", "imp108.pp"):
            compile_target(target)

    return compiled_sources


def generate(directory: Path, output: Path) -> None:
    files = {
        path.stem: path for path in directory.iterdir()
        if path.is_file() and DTD_PATTERN.fullmatch(path.name)
    }

    rows = []
    missing = []
    previous_source = None
    order = 0
    sources = compilation_order(directory)
    for source_name in sources:
        if not source_name.startswith("dtd"):
            previous_source = source_name
            continue

        path = files.get(Path(source_name).stem)
        if path is None:
            raise ValueError(f"makefile source does not exist: {source_name}")

        order += 1
        title = extract_title(path)
        if title is None:
            missing.append(path.name)
            title_text = "*Title not found*"
        else:
            title_text = markdown_title(title)
        previous = (
            "HOL bootstrap (no preceding source)"
            if previous_source is None
            else f"[{Path(previous_source).stem}]({previous_source})"
        )
        rows.append(
            f"| {order} | [{path.stem}]({path.name}) | {title_text} | {previous} |"
        )
        previous_source = source_name

    not_compiled = sorted(
        set(files) - {
            Path(source_name).stem
            for source_name in sources
            if source_name.startswith("dtd")
        },
        key=lambda name: int(name[3:]),
    )
    not_compiled_rows = []
    for name in not_compiled:
        path = files[name]
        title = extract_title(path)
        if title is None:
            missing.append(path.name)
            title_text = "*Title not found*"
        else:
            title_text = markdown_title(title)
        not_compiled_rows.append(f"| [{name}]({path.name}) | {title_text} |")

    lines = [
        "# DTD Contents",
        "",
        "The table follows the serial HOL code-compilation order and dependencies in `hol.mkf`. "
        "The final column names the source compiled immediately before each DTD, which establishes "
        "its HOL context. Independent prerequisites may run in a different order with parallel make.",
        "",
        "Only DTDs compiled into the HOL database are listed in the table.",
        "",
        "| Order | DTD | Title | Immediately preceding source (HOL context) |",
        "| ---: | --- | --- | --- |",
        *rows,
        "",
    ]
    if not_compiled:
        lines.extend([
            "## Not compiled into the HOL database",
            "",
            "These DTDs are not part of the HOL database compilation sequence above.",
            "",
            "| DTD | Title |",
            "| --- | --- |",
            *not_compiled_rows,
            "",
        ])
    output.write_text("\n".join(lines), encoding="utf-8")

    if missing:
        print("Warning: no \\Title found in: " + ", ".join(missing))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a makefile-ordered index of HOL DTDs and their titles."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="directory containing hol.mkf and DTD sources (default: the script directory)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="output Markdown file (default: dtd_contents.md in the scanned directory)",
    )
    args = parser.parse_args()

    directory = args.directory.resolve()
    if not directory.is_dir():
        parser.error(f"not a directory: {directory}")
    if not (directory / "hol.mkf").is_file():
        parser.error(f"missing HOL makefile: {directory / 'hol.mkf'}")

    output = args.output.resolve() if args.output else directory / "dtd_contents.md"
    try:
        generate(directory, output)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
