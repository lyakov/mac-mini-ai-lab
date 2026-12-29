#!/usr/bin/env python3
"""Generate memory research charts from aggregate CSV measurements."""

import argparse
import csv
import math
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = DOCS / "measurements"

NAVY = "#142D45"
BLUE = "#1766A5"
TEAL = "#08766A"
ORANGE = "#B45309"
GRAY = "#526477"
GRID = "#DCE5ED"
PALE = "#EFF6FB"
WHITE = "#FFFFFF"

WIDTH = 1120


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_csv(name):
    with (DATA / name).open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        return list(csv.DictReader(stream))


def number(value):
    result = float(value)
    require(math.isfinite(result), "Nonfinite measurement")
    require(result >= 0, "Negative measurement")
    return result


def direction(rows, key):
    """Describe the change between chart endpoints."""

    first = number(rows[0][key])
    last = number(rows[-1][key])

    if last > first:
        return "increased"

    if last < first:
        return "decreased"

    return "was unchanged"


def declining(rows):
    """Check whether both throughput series decrease."""

    return all(
        number(a[key]) > number(b[key])
        for a, b in zip(rows, rows[1:])
        for key in (
            "prompt_tokens_per_second",
            "generation_tokens_per_second"
        )
    )


def validate_data(context, output):
    """Validate measurements before rendering any chart."""

    for row in context:

        def n(key):
            return number(row[key])

        require(
            0 < n("lifetime_peak_rss_gib") <= 12
            and 0 < n("kv_buffer_mib") <= 12288,
            "Memory axis"
        )

        require(
            0 < n("prompt_tokens_per_second") <= 1600
            and 0 < n("generation_tokens_per_second") <= 60,
            "Throughput axis"
        )

        require(
            abs(
                n("lifetime_peak_rss_mib") / 1024
                - n("lifetime_peak_rss_gib")
            ) < 0.000051,
            "RSS conversion"
        )

        require(
            abs(
                n("prompt_seconds")
                + n("generation_seconds")
                - n("engine_seconds")
            ) < 0.000151,
            "Engine time"
        )

        require(
            abs(
                n("active_peak_rss_mib")
                - n("loaded_idle_rss_mib")
                - n("active_increase_mib")
            ) < 0.00151,
            "RSS increase"
        )

        require(
            n("prompt_seconds") > 0
            and n("generation_seconds") > 0,
            "Invalid timing duration"
        )

        require(
            n("context") > 0
            and n("input_tokens") > 0
            and n("output_tokens") > 0
            and n("input_tokens") + n("output_tokens")
            <= n("context"),
            "Context capacity"
        )

        expected_utilization = (
            (n("input_tokens") + n("output_tokens"))
            / n("context") * 100
        )

        require(
            abs(
                expected_utilization
                - n("context_utilization_pct")
            ) < 0.00051,
            "Context utilization"
        )

        require(
            row["validation_passed"] == "True",
            "Original experiment validation"
        )

    reference = context[6]

    require(
        reference["test_id"] == "MEM-07",
        "Missing MEM-07 reference"
    )

    for row in output:

        reference_time = number(row["reference_seconds"])

        measured_time = number(row["median_engine_seconds"])

        require(
            0 < reference_time <= 100
            and 0 < measured_time <= 100,
            "Latency axis"
        )

        require(
            number(row["median_generation_tps"]) > 0,
            "Invalid generation throughput"
        )

        number(row["engine_cv_pct"])

        count = int(row["output_tokens"])

        expected = (
            number(reference["engine_seconds"])
            if count == 128
            else number(reference["prompt_seconds"])
            + (count - 1)
            / number(reference["generation_tokens_per_second"])
        )

        require(
            abs(reference_time - expected) < 0.001,
            "MEM-07 reference"
        )


class Chart:
    def __init__(self, height, title, description):
        self.height = height
        self.parts = [
            '<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" '
            'role="img" aria-labelledby="title description">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="description">{escape(description)}</desc>',
            '<g font-family="Arial, Helvetica, sans-serif">',
        ]
        self.rect(0, 0, WIDTH, height, WHITE)
        self.rect(0, 0, WIDTH, 7, TEAL)

    def text(self, x, y, value, size=16, color=NAVY,
             anchor="start", weight=400):
        self.parts.append(
            f'<text x="{x:.2f}" y="{y:.2f}" '
            f'font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}">'
            f'{escape(str(value))}</text>'
        )

    def rect(self, x, y, width, height, fill, radius=0):
        self.parts.append(
            f'<rect x="{x:.2f}" y="{y:.2f}" '
            f'width="{width:.2f}" height="{height:.2f}" '
            f'rx="{radius}" fill="{fill}"/>'
        )

    def line(self, x1, y1, x2, y2, color=GRID, width=1):
        self.parts.append(
            f'<line x1="{x1:.2f}" y1="{y1:.2f}" '
            f'x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{color}" stroke-width="{width}"/>'
        )

    def circle(self, x, y, radius, color):
        self.parts.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" '
            f'r="{radius}" fill="{color}" '
            'stroke="#FFFFFF" stroke-width="2"/>'
        )

    def header(self, title, subtitle):
        self.text(
            42, 40, "MAC MINI AI LAB   /   MEMORY RESEARCH",
            14, TEAL, weight=700
        )
        self.text(42, 80, title, 30, NAVY, weight=700)
        self.text(42, 111, subtitle, 17, GRAY)

    def footer(self, first, second):
        y = self.height - 75
        self.line(42, y, WIDTH - 42, y)
        self.text(42, y + 28, first, 15, GRAY)
        self.text(42, y + 53, second, 14, GRAY)

    def finish(self):
        result = "\n".join(self.parts + ["</g>", "</svg>"]) + "\n"
        ET.fromstring(result)
        return result


def positions(count):
    return [
        150 + i * 865 / (count - 1)
        for i in range(count)
    ]


def axes(chart, top, bottom, maximum, ticks, unit):
    chart.text(42, top - 22, unit, 16, GRAY, weight=700)

    for tick in ticks:
        y = bottom - tick / maximum * (bottom - top)
        chart.line(96, y, 1070, y)
        chart.text(83, y + 5, f"{tick:,}", 15, GRAY, "end")


def context_memory(rows):
    chart = Chart(
        700,
        "Context size and memory consumption",
        f"Peak resident memory {direction(rows, 'lifetime_peak_rss_gib')} from "
        f"{number(rows[0]['lifetime_peak_rss_gib']):.2f} GiB at 4K "
        f"to {number(rows[-1]['lifetime_peak_rss_gib']):.2f} GiB at 256K. "
        f"KV cache reached {max(number(r['kv_buffer_mib']) for r in rows)/1024:g} GiB."

    )

    chart.header(
        "Context size and memory consumption",
        "Qwen3.5-4B Q4_K_M  |  Apple M6  |  32 GiB unified memory"
    )

    chart.rect(43, 137, 20, 14, BLUE, 2)
    chart.text(72, 150, "Peak server RSS", 16)
    chart.rect(268, 137, 20, 14, TEAL, 2)
    chart.text(297, 150, "KV cache allocation", 16)

    chart.text(
        1070, 150, "Memory in GiB",
        15, GRAY, "end"
    )

    top, bottom = 205, 545

    axes(chart, top, bottom, 12, range(0, 13, 2), "GiB")

    for x, row in zip(positions(len(rows)), rows):
        context = int(row["context"])
        rss = number(row["lifetime_peak_rss_gib"])
        kv = number(row["kv_buffer_mib"]) / 1024

        for offset, value, color in [
            (-23, rss, BLUE),
            (23, kv, TEAL)
        ]:
            height = value / 12 * (bottom - top)

            chart.rect(
                x + offset - 18,
                bottom - height,
                36,
                height,
                color,
                3
            )

            label = (
                f"{value:.3f}".rstrip("0").rstrip(".")
                if value < 1 else f"{value:.2f}"
            )

            chart.text(
                x + offset,
                bottom - height - 9,
                label,
                14,
                color,
                "middle",
                700
            )

        chart.text(
            x, 573, f"{context // 1024}K",
            17, NAVY, "middle", 700
        )

    chart.text(
        580, 603, "Configured context (tokens)",
        16, GRAY, "middle"
    )

    chart.footer(
        "One measurement per configuration. Input occupied 87.5% "
        "of context with 128 output tokens.",
        "RSS and KV allocation overlap. Do not add the two values. "
        "Source: context-scaling.csv, MEM-04 through MEM-10."
    )

    return chart.finish()


def throughput_panel(chart, rows, key, title, top, bottom,
                     maximum, ticks, color):

    axes(chart, top, bottom, maximum, ticks, title)

    points = []

    for x, row in zip(positions(len(rows)), rows):
        value = number(row[key])
        y = bottom - value / maximum * (bottom - top)
        points.append((x, y, value))

    for first, second in zip(points, points[1:]):
        chart.line(
            first[0], first[1],
            second[0], second[1],
            color, 3
        )

    for x, y, value in points:
        chart.circle(x, y, 6, color)

        label = (
            f"{value:,.1f}" if maximum > 100
            else f"{value:.2f}"
        )

        chart.text(
            x, y - 13, label,
            15, color, "middle", 700
        )

    for x, row in zip(positions(len(rows)), rows):
        chart.text(
            x, bottom + 25,
            f'{int(row["context"]) // 1024}K',
            15, NAVY, "middle"
        )


def context_throughput(rows):
    chart = Chart(
        835,
        "Throughput by context size",
        "Prompt processing and generation speeds " +
        ("decline" if declining(rows) else "are shown") +
        " as configured context and input length increase together."

    )

    chart.header(
        "Throughput by context size",
        "Separate vertical scales for prompt processing and generation"
    )

    throughput_panel(
        chart, rows,
        "prompt_tokens_per_second",
        "Prompt processing (tokens/s)",
        195, 385,
        1600, [0, 400, 800, 1200, 1600],
        BLUE
    )

    throughput_panel(
        chart, rows,
        "generation_tokens_per_second",
        "Generation (tokens/s)",
        490, 680,
        60, [0, 15, 30, 45, 60],
        TEAL
    )

    chart.text(
        580, 735,
        "Configured context (tokens, doubling at each step)",
        16, GRAY, "middle"
    )

    chart.footer(
        "Qwen3.5-4B Q4_K_M. Synthetic input occupied 87.5% "
        "of each context. Output was fixed at 128 tokens.",
        "One observation per configuration. "
        "Source: context-scaling.csv, MEM-04 through MEM-10."
    )

    return chart.finish()


def output_latency(rows):
    chart = Chart(
        690,
        "Output length and measured engine time",
        f"Median engine time {direction(rows, 'median_engine_seconds')} from "
        f"{number(rows[0]['median_engine_seconds']):.2f} seconds for "
        f"128 tokens to {number(rows[-1]['median_engine_seconds']):.2f} seconds for 2048 tokens."

    )

    chart.header(
        "Output length and measured engine time",
        "32K context  |  28,672 input tokens  |  Three runs per output length"
    )

    chart.rect(43, 137, 20, 14, "#9BACBF", 2)
    chart.text(73, 150, "Reference time", 16)

    chart.rect(270, 137, 20, 14, BLUE, 2)
    chart.text(300, 150, "Measured median", 16)

    chart.text(
        1070, 150,
        "Engine time in seconds",
        15, GRAY, "end"
    )

    top, bottom = 205, 505

    axes(
        chart, top, bottom,
        100, [0, 20, 40, 60, 80, 100],
        "Seconds"
    )

    for index, row in enumerate(rows):

        x = 225 + index * 235

        reference = number(row["reference_seconds"])
        measured = number(row["median_engine_seconds"])

        difference = (measured / reference - 1) * 100

        for offset, value, color in [
            (-34, reference, "#9BACBF"),
            (34, measured, BLUE)
        ]:

            height = value / 100 * (bottom - top)

            chart.rect(
                x + offset - 28,
                bottom - height,
                56, height, color, 3
            )

            chart.text(
                x + offset,
                bottom - height - 10,
                f"{value:.2f}",
                16, NAVY, "middle", 700
            )

        chart.text(
            x, 535,
            f'{int(row["output_tokens"]):,} tokens',
            17, NAVY, "middle", 700
        )

        chart.text(
            x, 562,
            f"{difference:+.2f}%",
            16, TEAL, "middle", 700
        )

    chart.text(
        580, 594,
        "Percentage difference from reference time",
        15, GRAY, "middle"
    )

    chart.footer(
        "The 128-token reference was measured previously. "
        "Longer-output references were estimates.",
        "Engine time includes prompt processing and generation. "
        "Source: output-scaling.csv."
    )

    return chart.finish()


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    context = load_csv("context-scaling.csv")
    output = load_csv("output-scaling.csv")

    require(len(context) == 10, "Expected 10 context measurements")
    require(len(output) == 4, "Expected four output groups")

    require(
        [r["test_id"] for r in context] ==
        [f"MEM-{n:02d}" for n in range(1, 11)],
        "Unexpected experiment order"
    )

    scaling = context[3:]

    require(
        [int(r["context"]) for r in scaling] ==
        [4096, 8192, 16384, 32768, 65536, 131072, 262144],
        "Unexpected context sequence"
    )

    require(
        all(
            int(r["input_tokens"]) * 8 ==
            int(r["context"]) * 7
            and int(r["output_tokens"]) == 128
            and r["validation_passed"] == "True"
            for r in scaling
        ),
        "Inconsistent context conditions"
    )

    require(
        [int(r["output_tokens"]) for r in output] ==
        [128, 512, 1024, 2048],
        "Unexpected output sequence"
    )

    require(
        all(
            int(r["runs"]) == 3
            and int(r["context"]) == 32768
            and int(r["input_tokens"]) == 28672
            for r in output
        ),
        "Inconsistent output conditions"
    )

    validate_data(context, output)

    charts = {
        "context-memory.svg": context_memory(scaling),
        "context-throughput.svg": context_throughput(scaling),
        "output-latency.svg": output_latency(output)
    }

    outdated = []

    for filename, content in charts.items():

        path = DOCS / filename

        require(not path.is_symlink(), f"Invalid path: {filename}")

        if args.check:

            if (
                not path.is_file()
                or path.read_bytes().replace(b"\r\n", b"\n")
                != content.encode("utf-8")
            ):
                outdated.append(filename)
                print(filename, "MISSING OR OUTDATED")
            else:
                print(filename, "VERIFIED")

        else:

            path.write_bytes(content.encode("utf-8"))

            print(filename, "GENERATED")

    require(
        not outdated,
        "Missing or outdated charts: " + ", ".join(outdated),
    )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, csv.Error) as exc:
        raise SystemExit(f"Chart validation failed: {exc}")
