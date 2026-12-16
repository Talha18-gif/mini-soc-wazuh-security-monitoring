#!/usr/bin/env python3
"""Simple offline analyzer for plain-text authentication logs.

This is a learning/demo utility. It does not connect to Wazuh and does not
replace Wazuh rules. It scans a text file for common failed-login phrases.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from pathlib import Path

PATTERNS = (
    re.compile(r"failed password for (?:invalid user )?(\S+) from (\S+)", re.I),
    re.compile(r"authentication failure.*rhost=(\S+).*user=(\S+)", re.I),
    re.compile(r"failed login.*user[=: ]+(\S+).*ip[=: ]+(\S+)", re.I),
)

def analyze(path: Path) -> dict:
    findings = []
    for line_no, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        for pattern in PATTERNS:
            match = pattern.search(line)
            if match:
                first, second = match.groups()
                # Pattern 1: username, IP. Pattern 2: IP, username.
                if "rhost=" in line.lower():
                    source_ip, username = first, second
                else:
                    username, source_ip = first, second
                findings.append({
                    "line": line_no,
                    "username": username,
                    "source": source_ip,
                    "event": "failed_login",
                    "evidence": line.strip(),
                })
                break
    counts = Counter(item["source"] for item in findings)
    return {
        "input_file": str(path),
        "failed_login_count": len(findings),
        "top_sources": [{"source": ip, "count": count} for ip, count in counts.most_common()],
        "findings": findings,
        "note": "Offline text analysis only; validate all findings against original logs."
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logfile", type=Path, help="Path to a plain-text log file")
    parser.add_argument("--json", type=Path, help="Optional output JSON path")
    args = parser.parse_args()
    if not args.logfile.is_file():
        parser.error(f"File not found: {args.logfile}")
    result = analyze(args.logfile)
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.json:
        args.json.write_text(rendered + "\n")
        print(f"\nSaved JSON report to {args.json}")

if __name__ == "__main__":
    main()
