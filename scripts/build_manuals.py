"""Generate and verify Markdown manuals using Python 3.9+."""

import argparse
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUTPUT = ROOT / "manuals"

plans = {
'Build Guide': ([*range(11),13], 'For a new build start at section 1. For the current research sequence, see the [roadmap](../ROADMAP.md). Stop before erasing if the device identity is unclear.'),
'User Manual': ([0,8,9,10,11,12,13,14], 'For daily use, start with section 13, then use section 8 to start the engine and 13A to open the interface. Setup and installation are in the Build Guide.'),
'Administrator Manual': ([0,2,4,5,6,7,8,9,13,14], 'Start with section 13 for operations and section 5 for backups. Sections 2 and 4 cover initial setup. Never repeat the erase procedure during routine maintenance. See the Build Guide for MLX installation in section 10A.')}


def load_chapters():
    """Read each numbered source chapter exactly once."""

    chapters = {}
    errors = []

    for number in range(15):

        candidates = sorted(
            DOCS.glob(f"{number:02d}-*.md")
        )

        if not candidates:
            errors.append(
                f"Missing source chapter: {number:02d}"
            )
            continue

        if len(candidates) != 1:
            names = ", ".join(p.name for p in candidates)
            errors.append(
                f"Duplicate source chapter {number:02d}: {names}"
            )
            continue

        path = candidates[0]

        try:
            text = path.read_text(encoding="utf-8").strip()
        except (OSError, UnicodeError) as exc:
            errors.append(
                f"Cannot read source chapter {path.name}: {exc}"
            )
            continue

        prefix = (
            "## " + str(number) + "."
            if number else "## Overview"
        )

        if not text.startswith(prefix):
            errors.append(
                f"Invalid chapter heading: {path.name}"
            )

        if text.count(chr(126) * 3) % 2:
            errors.append(
                f"Unbalanced tilde fences: {path.name}"
            )

        chapters[number] = text

    assigned = set().union(
        *(set(plan[0]) for plan in plans.values())
    )

    if assigned != set(range(15)):
        errors.append(
            "Manual plans do not cover the expected chapters"
        )

    return chapters, errors


def render_manual(title, chapter_ids, introduction, chapters):
    """Render one manual from its assigned chapters."""

    contents = []

    for number in chapter_ids:

        heading = chapters[number].splitlines()[0][3:]

        anchor = re.sub(
            r"[^\w -]",
            "",
            heading.lower()
        ).replace(" ", "-")

        contents.append(
            f"- [{heading}](#{anchor})"
        )

    sections = [
        "# Mac Mini AI Lab | " + title,
        introduction,
        "Generated from numbered chapters in docs/. "
        "Section numbers are shared across manuals.",
        "## Contents",
        "\n".join(contents)
    ]

    sections.extend(chapters[i] for i in chapter_ids)

    return "\n\n".join(sections) + "\n"


def main():

    parser = argparse.ArgumentParser(
        description="Generate or verify the project manuals.",
        allow_abbrev=False
    )

    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify all manuals without writing files."
    )

    args = parser.parse_args()

    chapters, errors = load_chapters()

    if errors:

        for error in errors:
            print(error, file=sys.stderr)

        print(
            f"Source validation failed: {len(errors)} issue(s)",
            file=sys.stderr
        )

        return 1

    manuals = {}

    for title, (chapter_ids, introduction) in plans.items():

        filename = title.replace(" ", "-") + ".md"

        content = render_manual(
            title,
            chapter_ids,
            introduction,
            chapters
        )

        manuals[filename] = (content, len(chapter_ids))

    if not args.check:

        try:
            OUTPUT.mkdir(exist_ok=True)
        except OSError as exc:
            print(
                f"Cannot create manuals directory: {exc}",
                file=sys.stderr
            )
            return 1

    verified = 0

    for filename, (content, count) in manuals.items():

        path = OUTPUT / filename

        if path.is_symlink():

            errors.append(
                f"Invalid manual path: {filename}"
            )

            continue

        if args.check:

            if not path.is_file():

                errors.append(
                    f"Missing manual: {filename}"
                )

                continue

            try:
                existing = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:

                errors.append(
                    f"Cannot read manual {filename}: {exc}"
                )

                continue

            if existing != content:

                errors.append(
                    f"Stale manual: {filename}"
                )

                continue

            print(filename, count, "chapters VERIFIED")

        else:

            try:
                path.write_bytes(content.encode("utf-8"))
            except OSError as exc:

                errors.append(
                    f"Cannot write manual {filename}: {exc}"
                )

                continue

            print(filename, count, "chapters GENERATED")

        verified += 1

    if errors:

        for error in errors:
            print(error, file=sys.stderr)

        print(
            f"Manual processing failed: {len(errors)} issue(s)",
            file=sys.stderr
        )

        return 1

    action = "verified" if args.check else "generated"

    print(f"Manuals {action}: {verified}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
