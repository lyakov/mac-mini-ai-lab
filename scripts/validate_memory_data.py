"""Validate published memory research datasets and selected documentation."""

import argparse
import csv
import math
import subprocess
import sys
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "measurements"

PROFILES = (
    "Quick", "Interactive", "Standard", "Default",
    "Extended", "Batch", "Research",
)

OUTPUTS = (128, 512, 1024, 2048)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value):
    result = float(value)
    require(math.isfinite(result), "Non-finite number")
    require(result >= 0, "Negative measurement")
    return result


def integer(value):
    result = int(value)
    require(result >= 0, "Negative integer")
    return result


def boolean(value):
    require(value in ("True", "False"), "Invalid Boolean")
    return value == "True"


def close(actual, expected, tolerance, label):
    actual = number(actual)
    require(
        abs(actual - expected) <= tolerance,
        f"{label}: observed {actual}, expected {expected}",
    )


def rounded(value):
    return str(
        Decimal(str(value)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
    )


def load(name, count, width):
    path = DATA / name

    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []

        require(len(headers) == width, f"{name}: column count")
        require(len(set(headers)) == width, f"{name}: duplicate header")
        require(all(headers), f"{name}: empty header")

        rows = list(reader)

    require(len(rows) == count, f"{name}: record count")

    for index, row in enumerate(rows, 2):
        require(
            None not in row and None not in row.values(),
            f"{name}: malformed row {index}",
        )

    print(f"{name}: {count} records, {width} fields PASS")
    return rows


def validate_throughput(row):
    """Reconcile rates with published measurement precision."""

    name = row["test_id"]

    time_half_unit = Decimal("0.00005")
    rate_half_unit = Decimal("0.0005")

    metrics = (
        ("prompt", "input_tokens", 0),
        ("generation", "output_tokens", 1),
    )

    for metric, token_field, adjustment in metrics:

        tokens = Decimal(row[token_field]) - adjustment
        seconds = Decimal(row[metric + "_seconds"])
        rate = Decimal(row[metric + "_tokens_per_second"])

        require(
            tokens.is_finite()
            and seconds.is_finite()
            and rate.is_finite(),
            f"{name}: non-finite {metric} measurement",
        )

        require(
            tokens > 0
            and seconds > time_half_unit
            and rate > rate_half_unit,
            f"{name}: invalid {metric} measurement",
        )

        # Timings are published to four decimal places.
        # Throughput is published to three decimal places.
        # The two rounding intervals must overlap.

        minimum_rate = tokens / (seconds + time_half_unit)
        maximum_rate = tokens / (seconds - time_half_unit)

        require(
            rate + rate_half_unit >= minimum_rate
            and rate - rate_half_unit <= maximum_rate,
            f"{name}: {metric} throughput identity mismatch",
        )


def validate_context(rows):
    records = {}

    for index, row in enumerate(rows, 1):
        name = f"MEM-{index:02d}"

        require(row["test_id"] == name, f"{name}: identifier")

        context = 4096 * 2 ** max(0, index - 4)
        inputs = (512, 1024, 2048)[index - 1] if index <= 3 else context * 7 // 8

        require(integer(row["context"]) == context, f"{name}: context")
        require(integer(row["input_tokens"]) == inputs, f"{name}: input")
        require(integer(row["output_tokens"]) == 128, f"{name}: output")

        require(boolean(row["validation_passed"]), f"{name}: validation")
        require(boolean(row["zero_swap_at_checkpoints"]), f"{name}: swap")
        require(integer(row["swap_checkpoints"]) == 6, f"{name}: checkpoints")
        require(integer(row["inference_samples"]) > 0, f"{name}: samples")

        close(row["kv_buffer_mib"], context / 32, 0.0001, name + " KV")

        close(
            row["context_utilization_pct"],
            100 * (inputs + 128) / context,
            0.00051,
            name + " utilization",
        )

        close(
            row["lifetime_peak_rss_gib"],
            number(row["lifetime_peak_rss_mib"]) / 1024,
            0.000051,
            name + " RSS conversion",
        )

        close(
            row["active_increase_mib"],
            number(row["active_peak_rss_mib"])
            - number(row["loaded_idle_rss_mib"]),
            0.00151,
            name + " active increase",
        )

        close(
            row["engine_seconds"],
            number(row["prompt_seconds"])
            + number(row["generation_seconds"]),
            0.000151,
            name + " engine time",
        )

        for key in (
            "startup_seconds", "post_inference_rss_mib",
            "peak_footprint_mib", "prompt_tokens_per_second",
            "generation_tokens_per_second",
        ):
            require(number(row[key]) > 0, f"{name}: {key}")

        validate_throughput(row)

        records[name] = row
        print(name, "PASS")

    require(
        sum(integer(r["input_tokens"]) for r in rows) == 458752,
        "Context input total",
    )

    require(
        sum(integer(r["output_tokens"]) for r in rows) == 1280,
        "Context output total",
    )

    return records


def validate_output(rows, context):
    records = {}
    reference = context["MEM-07"]

    for row in rows:
        output = integer(row["output_tokens"])
        label = f"Output {output}"

        require(output in OUTPUTS, label + ": unexpected length")
        require(output not in records, label + ": duplicate length")
        require(integer(row["context"]) == 32768, label + ": context")
        require(integer(row["input_tokens"]) == 28672, label + ": input")
        require(integer(row["runs"]) == 3, label + ": repetitions")

        for key in ("median_engine_seconds", "median_generation_tps"):
            require(number(row[key]) > 0, label + ": " + key)

        number(row["engine_cv_pct"])

        if output == 128:
            expected = number(reference["engine_seconds"])
        else:
            expected = (
                number(reference["prompt_seconds"])
                + (output - 1)
                / number(reference["generation_tokens_per_second"])
            )

        close(row["reference_seconds"], expected, 0.001, label)

        records[output] = row
        print(label, "PASS")

    require(set(records) == set(OUTPUTS), "Output coverage")

    require(
        sum(integer(r["runs"]) for r in rows) == 12,
        "Output repetition total",
    )

    require(
        sum(integer(r["output_tokens"]) * integer(r["runs"]) for r in rows)
        == 11136,
        "Output token total",
    )

    return records


def validate_profiles(rows, context):
    records = {}

    mappings = {
        "kv_mib": "kv_buffer_mib",
        "peak_rss_gib": "lifetime_peak_rss_gib",
        "prompt_tps": "prompt_tokens_per_second",
        "generation_tps": "generation_tokens_per_second",
        "measured_engine_seconds": "engine_seconds",
    }

    for index, row in enumerate(rows, 4):
        profile = PROFILES[index - 4]
        reference = f"MEM-{index:02d}"
        original = context[reference]

        require(row["profile"] == profile, profile + ": name")
        require(row["reference_test"] == reference, profile + ": reference")

        capacity = integer(row["context"])
        inputs = integer(row["tested_input_tokens"])
        output = integer(row["tested_output_tokens"])

        require(capacity == integer(original["context"]), profile + ": context")
        require(inputs == integer(original["input_tokens"]), profile + ": input")
        require(output == 128, profile + ": output")

        require(
            integer(row["remaining_context_tokens"])
            == capacity - inputs - output,
            profile + ": remaining capacity",
        )

        for key, original_key in mappings.items():
            close(
                row[key],
                number(original[original_key]),
                0.000001,
                profile + ": " + key,
            )

        for key in (
            "provisional_default",
            "sustained_inference_tested",
            "repeated_loading_tested",
        ):
            require(
                boolean(row[key]) == (profile == "Default"),
                profile + ": " + key,
            )

        require(
            not boolean(row["application_accuracy_validated"]),
            profile + ": unsupported accuracy claim",
        )

        require(row["proposed_use"].strip(), profile + ": missing use")

        records[profile] = row
        print(profile, reference, "PASS")

    return records


def validate_catalog(rows, context, output, profiles):
    seen = set()
    counts = Counter()
    zero_reserve = 0
    positive_reserve = 0
    errors = []

    for row in rows:
        profile = row["profile"]
        length = integer(row["output_tokens"])
        key = (profile, length)
        label = f"{profile}/{length}"

        require(profile in profiles, label + ": unknown profile")
        require(length in OUTPUTS, label + ": unknown output")
        require(key not in seen, label + ": duplicate")
        seen.add(key)

        original = profiles[profile]
        measurement = context[original["reference_test"]]

        capacity = integer(row["context"])
        inputs = integer(row["input_tokens"])

        require(capacity == integer(original["context"]), label + ": context")
        require(
            inputs == integer(original["tested_input_tokens"]),
            label + ": input",
        )

        remaining = capacity - inputs - length

        require(
            boolean(row["fits_context"]) == (remaining >= 0),
            label + ": fits_context",
        )

        require(
            boolean(row["zero_context_reserve"]) == (remaining == 0),
            label + ": reserve flag",
        )

        require(
            not boolean(row["application_accuracy_validated"]),
            label + ": unsupported accuracy claim",
        )

        if remaining < 0:
            status = "DOES_NOT_FIT"
            repetitions = 0
            evidence = "Context capacity"

            require(row["remaining_tokens"] == "", label + ": invalid reserve")
            require(row["engine_seconds"] == "", label + ": invalid timing")

        else:
            require(
                integer(row["remaining_tokens"]) == remaining,
                label + ": remaining tokens",
            )

            zero_reserve += int(remaining == 0)
            positive_reserve += int(remaining > 0)

            if profile == "Default":
                status = "MEASURED_MEDIAN"
                repetitions = 3
                evidence = "OUTPUT-01"

                close(
                    row["engine_seconds"],
                    number(output[length]["median_engine_seconds"]),
                    0.000001,
                    label + ": measured median",
                )

            elif length == 128:
                status = "MEASURED_SINGLE_RUN"
                repetitions = 1
                evidence = original["reference_test"]

                close(
                    row["engine_seconds"],
                    number(measurement["engine_seconds"]),
                    0.000001,
                    label + ": measured timing",
                )

            else:
                status = "ESTIMATED"
                repetitions = 0
                evidence = "Operating profiles v1"

                expected = (
                    number(measurement["prompt_seconds"])
                    + (length - 1)
                    / number(measurement["generation_tokens_per_second"])
                )

                actual = number(row["engine_seconds"])
                errors.append(abs(actual - expected))
                close(actual, expected, 0.001, label + ": estimate")

        require(row["timing_status"] == status, label + ": evidence status")
        require(integer(row["repetitions"]) == repetitions, label + ": runs")
        require(row["evidence"] == evidence, label + ": evidence source")

        counts[status] += 1
        print(label, status, "PASS")

    expected = {
        (profile, length)
        for profile in PROFILES
        for length in OUTPUTS
    }

    require(seen == expected, "Incomplete timing matrix")

    require(
        counts == Counter({
            "MEASURED_SINGLE_RUN": 6,
            "MEASURED_MEDIAN": 4,
            "ESTIMATED": 15,
            "DOES_NOT_FIT": 3,
        }),
        "Timing evidence distribution",
    )

    require(zero_reserve == 3, "Zero-reserve count")
    require(positive_reserve == 22, "Positive-reserve count")
    require(len(errors) == 15, "Estimate count")

    print("Evidence distribution:", dict(counts))
    print("Zero reserve:", zero_reserve)
    print("Positive reserve:", positive_reserve)
    print("Maximum estimate difference:", round(max(errors), 9))


def publication_table(path, header, occurrence=0):
    """Read one Markdown table using its exact header."""

    lines = (ROOT / path).read_text(
        encoding="utf-8"
    ).splitlines()

    def cells(line):
        return [
            value.strip().replace("**", "")
            for value in line.strip().strip("|").split("|")
        ]

    matches = [
        index
        for index, line in enumerate(lines)
        if line.strip().startswith("|")
        and cells(line) == header
    ]

    require(
        len(matches) > occurrence,
        f"{path}: missing table {header}",
    )

    index = matches[occurrence]

    require(
        index + 1 < len(lines),
        f"{path}: missing table separator",
    )

    separator = cells(lines[index + 1])

    require(
        len(separator) == len(header)
        and all(
            len(item.strip(":")) >= 3
            and set(item.strip(":")) == {"-"}
            for item in separator
        ),
        f"{path}: invalid table separator",
    )

    rows = []

    for line in lines[index + 2:]:

        if not line.strip().startswith("|"):
            break

        values = cells(line)

        require(
            len(values) == len(header),
            f"{path}: inconsistent table width",
        )

        rows.append(values)

    return rows


def validate_guide_tables(catalog_rows):
    """Check all published timing and reserve combinations."""

    path = "docs/operating-profiles.md"

    header = [
        "Profile",
        "128 tokens",
        "512 tokens",
        "1,024 tokens",
        "2,048 tokens",
    ]

    timings = publication_table(path, header, 0)
    reserves = publication_table(path, header, 1)

    require(
        len(timings) == len(PROFILES)
        and len(reserves) == len(PROFILES),
        "Operating guide profile count mismatch",
    )

    catalog = {
        (row["profile"], integer(row["output_tokens"])): row
        for row in catalog_rows
    }

    require(
        len(catalog) == 28,
        "Operating guide catalog identity mismatch",
    )

    labels = {
        "MEASURED_SINGLE_RUN": "S",
        "MEASURED_MEDIAN": "M",
        "ESTIMATED": "E",
    }

    for index, profile in enumerate(PROFILES):

        timing = timings[index]
        reserve = reserves[index]

        require(
            timing[0] == profile and reserve[0] == profile,
            f"Operating guide profile mismatch: {profile}",
        )

        for column, output in enumerate(OUTPUTS, 1):

            row = catalog[(profile, output)]

            status = row["timing_status"]
            zero = boolean(row["zero_context_reserve"])

            if status == "DOES_NOT_FIT":
                expected_time = "N/A"
                expected_reserve = "N/A"
            else:
                expected_time = (
                    f'{Decimal(rounded(row["engine_seconds"])):,.2f}'
                    + " " + labels[status]
                    + ("*" if zero else "")
                )

                expected_reserve = (
                    f'{integer(row["remaining_tokens"]):,}'
                )

            require(
                timing[column] == expected_time,
                f"Guide timing mismatch: {profile}/{output}",
            )

            require(
                reserve[column] == expected_reserve,
                f"Guide reserve mismatch: {profile}/{output}",
            )

        print("Operating guide", profile, "PASS")


def validate_memory_table(context):
    """Reconcile the seven context scaling measurements."""

    path = "docs/memory-results.md"

    header = [
        "Test", "Context", "Input", "Peak RSS GiB",
        "KV MiB", "Prompt t/s", "Generation t/s", "Seconds",
    ]

    lines = (ROOT / path).read_text(
        encoding="utf-8"
    ).splitlines()

    matches = [
        index for index, line in enumerate(lines)
        if [
            value.strip()
            for value in line.strip().strip("|").split("|")
        ] == header
    ]

    tables = [
        publication_table(path, header, index)
        for index in range(len(matches))
    ]

    candidates = [
        table for table in tables
        if table and table[0][0] == "MEM-04"
    ]

    require(
        len(candidates) == 1 and len(candidates[0]) == 7,
        "Memory report scaling table mismatch",
    )

    for index, published in enumerate(candidates[0], 4):

        name = f"MEM-{index:02d}"
        row = context[name]

        expected = [
            name,
            str(integer(row["context"])),
            str(integer(row["input_tokens"])),
            f'{number(row["lifetime_peak_rss_gib"]):.4f}',
            f'{number(row["kv_buffer_mib"]):.0f}',
            f'{number(row["prompt_tokens_per_second"]):.3f}',
            f'{number(row["generation_tokens_per_second"]):.3f}',
            f'{number(row["engine_seconds"]):.3f}',
        ]

        require(
            published == expected,
            f"Memory report measurement mismatch: {name}",
        )

    print("Memory report scaling rows: 7 PASS")


def validate_release_tables(context, output, profiles):
    """Check the release tables against public measurements."""

    path = "docs/releases/v0.9.0.md"

    scaling = publication_table(
        path,
        [
            "Context", "Input tokens", "Peak RSS",
            "Generation tokens/s", "Engine seconds",
        ],
    )

    require(
        len(scaling) == 7,
        "Release context row count mismatch",
    )

    for index, published in enumerate(scaling, 4):

        name = f"MEM-{index:02d}"
        row = context[name]

        expected = [
            f'{integer(row["context"]) // 1024}K',
            f'{integer(row["input_tokens"]):,}',
            rounded(row["lifetime_peak_rss_gib"]) + " GiB",
            rounded(row["generation_tokens_per_second"]),
            rounded(row["engine_seconds"]),
        ]

        require(
            published == expected,
            f"Release context mismatch: {name}",
        )

    print("Release context rows: 7 PASS")

    timing = publication_table(
        path,
        [
            "Output tokens",
            "Median engine seconds",
            "Median generation tokens/s",
        ],
    )

    require(
        len(timing) == 4,
        "Release output row count mismatch",
    )

    for index, length in enumerate(OUTPUTS):

        row = output[length]

        expected = [
            f"{length:,}",
            f'{number(row["median_engine_seconds"]):.4f}',
            f'{number(row["median_generation_tps"]):.4f}',
        ]

        require(
            timing[index] == expected,
            f"Release output mismatch: {length}",
        )

    print("Release output rows: 4 PASS")

    recommendations = publication_table(
        path,
        ["Profile", "Context", "Suggested use"],
    )

    require(
        len(recommendations) == 7,
        "Release profile row count mismatch",
    )

    for index, profile in enumerate(PROFILES):

        row = profiles[profile]

        expected = [
            profile,
            f'{integer(row["context"]) // 1024}K',
            row["proposed_use"].strip(),
        ]

        require(
            recommendations[index] == expected,
            f"Release profile mismatch: {profile}",
        )

    print("Release operating profiles: 7 PASS")


def validate_publication(context, output):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    guide = (ROOT / "docs/operating-profiles.md").read_text(encoding="utf-8")

    normalized = readme.replace("**", "")

    for index in range(4, 11):
        name = f"MEM-{index:02d}"
        row = context[name]

        size = integer(row["context"]) // 1024
        inputs = integer(row["input_tokens"])
        rss = rounded(row["lifetime_peak_rss_gib"])
        rate = rounded(row["generation_tokens_per_second"])
        seconds = rounded(row["engine_seconds"])

        expected = (
            f"| {size}K | {inputs:,} | {rss} GiB | "
            f"{rate} tokens/s | {seconds} s |"
        )

        require(
            normalized.count(expected) == 1,
            "README context table mismatch: " + name,
        )

        print("README", name, "PASS")

    medians = []

    for length in OUTPUTS:
        seconds = rounded(output[length]["median_engine_seconds"])
        expected = f"| {length:,} | {seconds} seconds |"

        require(
            normalized.count(expected) == 1,
            f"README output timing mismatch: {length}",
        )

        medians.append(seconds + " M")
        print("README output", length, "PASS")

    expected = "| Default | " + " | ".join(medians) + " |"

    require(
        guide.replace("**", "").count(expected) == 1,
        "Operating guide default timing mismatch",
    )

    print("Operating guide median timing row PASS")


def main():
    parser = argparse.ArgumentParser(
        description="Verify published v0.9.0 memory research.",
        allow_abbrev=False,
    )

    parser.add_argument(
        "--check",
        action="store_true",
        required=True,
        help="Perform read-only research validation.",
    )

    parser.parse_args()

    context_rows = load("context-scaling.csv", 10, 23)
    output_rows = load("output-scaling.csv", 4, 8)
    profile_rows = load("operating-profiles.csv", 7, 16)
    catalog_rows = load("output-timing-catalog.csv", 28, 12)

    print("=== CONTEXT MEASUREMENTS ===")
    context = validate_context(context_rows)

    print("=== OUTPUT MEASUREMENTS ===")
    output = validate_output(output_rows, context)

    print("=== OPERATING PROFILES ===")
    profiles = validate_profiles(profile_rows, context)

    print("=== TIMING CATALOG ===")
    validate_catalog(catalog_rows, context, output, profiles)

    print("=== PUBLICATION CONSISTENCY ===")
    validate_publication(context, output)
    validate_guide_tables(catalog_rows)
    validate_memory_table(context)
    validate_release_tables(context, output, profiles)

    print("=== CHART CONSISTENCY ===")

    result = subprocess.run(
        [
            sys.executable, "-B",
            str(ROOT / "scripts/build_memory_charts.py"),
            "--check",
        ],
        cwd=ROOT,
    )

    require(result.returncode == 0, "Chart validation failed")

    print("Datasets verified: 4")
    print("Records verified: 49")
    print("Operating profiles verified: 7")
    print("Timing combinations verified: 28")
    print("Timing estimates verified: 15")
    print("Throughput identities verified: 20")
    print("Operating guide timing cells verified: 28")
    print("Operating guide reserve cells verified: 28")
    print("Memory report rows verified: 7")
    print("Release measurement rows verified: 11")
    print("Release profile rows verified: 7")
    print("RESEARCH DATA VALIDATION PASSED")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, csv.Error,
            ArithmeticError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
