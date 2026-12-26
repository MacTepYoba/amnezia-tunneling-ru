#!/usr/bin/env python3
"""Mirror upstream JSON files and produce matching deduplicated TXT lists."""
import argparse
import ipaddress
import json
import re
import tempfile
from pathlib import Path

FILES = ("amnezia.json", "amnezia-ip-lite.json", "amnezia-ip.json")
LABEL = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?")


def normalize(value):
    if not isinstance(value, str):
        raise ValueError("Address must be a string")
    value = value.strip()
    if not value:
        return None
    if "/" in value:
        return str(ipaddress.ip_network(value, strict=False))
    try:
        return str(ipaddress.ip_address(value))
    except ValueError:
        pass
    domain = value.rstrip(".").encode("idna").decode("ascii").lower()
    if not domain or len(domain) > 253 or not all(
        LABEL.fullmatch(part) for part in domain.split(".")
    ) or all(c.isdigit() or c == "." for c in domain):
        raise ValueError(f"Invalid domain: {value!r}")
    return domain


def extract_entries(data):
    if not isinstance(data, list):
        raise ValueError("Expected a JSON array")
    entries = {}
    for number, item in enumerate(data, 1):
        try:
            if not isinstance(item, dict) or not any(
                key in item for key in ("hostname", "ip", "ips")
            ):
                raise ValueError("Unknown record structure")
            for key in ("hostname", "ip", "ips"):
                values = item.get(key)
                if values is None:
                    continue
                if isinstance(values, str):
                    values = [values]
                if not isinstance(values, list):
                    raise ValueError(f"Invalid field {key}")
                for value in values:
                    entry = normalize(value)
                    if entry:
                        entries[entry] = None
        except (ValueError, UnicodeError) as exc:
            raise ValueError(f"Record {number}: {exc}") from exc
    if not entries:
        raise ValueError("Empty list refused")
    return list(entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Downloaded upstream JSON directory")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    # Read and validate ALL inputs before touching any existing list.
    payloads = {}
    counts = {}
    for filename in FILES:
        raw = (args.source / filename).read_bytes()
        try:
            entries = extract_entries(json.loads(raw.decode("utf-8-sig")))
        except (ValueError, UnicodeError) as exc:
            raise SystemExit(f"{filename}: {exc}") from exc
        payloads[filename] = raw  # Exact original bytes, not re-serialized JSON.
        txt_name = Path(filename).with_suffix(".txt").name
        payloads[txt_name] = ("\n".join(entries) + "\n").encode("utf-8")
        counts[txt_name] = len(entries)

    # Stage all six files on the destination filesystem before replacing.
    # GitHub Actions will publish a commit only if this entire step succeeds.
    with tempfile.TemporaryDirectory(prefix=".amnezia-sync-", dir=args.output) as stage:
        stage = Path(stage)
        for filename, raw in payloads.items():
            (stage / filename).write_bytes(raw)
        for filename in payloads:
            (stage / filename).replace(args.output / filename)

    for filename, count in counts.items():
        print(f"{filename}: {count} unique entries")


if __name__ == "__main__":
    main()
