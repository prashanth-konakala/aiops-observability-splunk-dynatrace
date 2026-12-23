"""Summarise JSON log lines by level and service (example utility)."""
import collections
import json
import sys


def summarise(lines):
    counts = collections.Counter()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            counts[("unparsed", "-")] += 1
            continue
        counts[(record.get("level", "unknown"), record.get("service", "-"))] += 1
    return counts


def main(argv):
    source = open(argv[1], encoding="utf-8") if len(argv) > 1 else sys.stdin
    for (level, service), count in sorted(summarise(source).items()):
        print(f"{level:10s} {service:20s} {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
