#!/usr/bin/env python3
"""Check explicit text requirements; never certify meaning, tone, or correctness."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

TEXT_LIMIT = 1_000_000
CONTRACT_LIMIT = 100_000
FIELDS = {"required_literals", "required_alternatives", "avoid_phrases", "manual_checks"}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def normalize(text):
    return " ".join(text.casefold().split())


def read_text(path, limit):
    if path == "-":
        data = sys.stdin.buffer.read(limit + 1)
    else:
        with Path(path).open("rb") as stream:
            data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("input exceeds {} bytes".format(limit))
    return data.decode("utf-8-sig")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate contract key: " + key)
        result[key] = value
    return result


def string_list(value, field, limit=100):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError(field + " must be an array of at most {} strings".format(limit))
    for item in value:
        if not isinstance(item, str) or not normalize(item) or len(item) > 1000:
            raise ValueError(field + " requires nonblank strings of at most 1000 characters")
    return value


def load_contract(path):
    data = {} if path is None else json.loads(
        read_text(path, CONTRACT_LIMIT), object_pairs_hook=unique_object
    )
    if not isinstance(data, dict):
        raise ValueError("contract must be a JSON object")
    unknown = sorted(set(data) - FIELDS)
    if unknown:
        raise ValueError("unknown contract fields: " + ", ".join(unknown))
    result = {}
    for field in sorted(FIELDS - {"required_alternatives"}):
        result[field] = string_list(data.get(field, []), field)
    groups = data.get("required_alternatives", [])
    if not isinstance(groups, list) or len(groups) > 100:
        raise ValueError("required_alternatives must be an array of at most 100 groups")
    for group in groups:
        string_list(group, "required_alternatives group", limit=20)
        if not group:
            raise ValueError("required_alternatives groups must not be empty")
    result["required_alternatives"] = groups
    return result


def check(text, contract):
    normalized = normalize(text)
    if not normalized:
        raise ValueError("response text must not be blank")
    missing = [x for x in contract["required_literals"] if normalize(x) not in normalized]
    missing_groups = [group for group in contract["required_alternatives"]
                      if not any(normalize(x) in normalized for x in group)]
    warnings = []
    for phrase in contract["avoid_phrases"]:
        if normalize(phrase) in normalized:
            warnings.append({"kind": "avoided_phrase_present", "phrase": phrase})
    paragraphs = [normalize(p) for p in re.split(r"\n\s*\n", text) if len(normalize(p)) >= 40]
    for paragraph, count in Counter(paragraphs).items():
        if count > 1:
            warnings.append({"kind": "repeated_paragraph", "occurrences": count,
                             "excerpt": paragraph[:160]})
    has_requirements = bool(contract["required_literals"] or contract["required_alternatives"])
    status = ("missing_literal_requirements" if missing or missing_groups else
              "literal_requirements_satisfied" if has_requirements else "no_literal_requirements")
    return {
        "literal_status": status,
        "semantic_status": "not_checked",
        "matching": "Unicode case-folding and whitespace collapse; substring presence only",
        "missing_literals": missing,
        "missing_alternative_groups": missing_groups,
        "warnings": warnings,
        "manual_checks_pending": contract["manual_checks"],
        "note": "Presence does not establish meaning, polarity, numeric equivalence, or truth. "
                "Exit 0 only means no declared literal requirement was missing.",
    }


def main(argv=None):
    parser = Parser(description=__doc__)
    parser.add_argument("--text", required=True, help="UTF-8 response file, or - for stdin")
    parser.add_argument("--contract", help="JSON requirements file (optional)")
    try:
        args = parser.parse_args(argv)
        if args.contract == "-":
            raise ValueError("--contract requires a file; only --text accepts stdin")
        report = check(read_text(args.text, TEXT_LIMIT), load_contract(args.contract))
    except (OSError, UnicodeError, ValueError, RecursionError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["literal_status"] == "missing_literal_requirements" else 0


if __name__ == "__main__":
    sys.exit(main())
