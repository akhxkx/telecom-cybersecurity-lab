
import re
import argparse
import json
import csv

from collections import Counter
from pathlib import Path


SSH_PATTERN = re.compile(
    r"(?P<timestamp>\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})\s+"
    r"(?P<hostname>\S+)\s+"
    r"sshd\[\d+\]:\s+"
    r"(?P<event>Accepted|Failed)\s+"
    r"(?P<method>password|publickey)\s+for\s+"
    r"(?:invalid user\s+)?"
    r"(?P<username>\S+)\s+from\s+"
    r"(?P<ip>\S+)\s+port\s+"
    r"(?P<port>\d+)\s+ssh2"
)


def parse_line(line):
    match = SSH_PATTERN.search(line)

    if match:
        return match.groupdict()

    return None


def parse_log(file_path):
    events = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            event = parse_line(line)

            if event:
                events.append(event)

    return events


def analyze_events(events):
    successful = 0
    failed = 0

    unique_ips = set()
    failed_by_ip = Counter()

    for event in events:
        ip = event["ip"]
        unique_ips.add(ip)

        if event["event"] == "Accepted":
            successful += 1

        elif event["event"] == "Failed":
            failed += 1
            failed_by_ip[ip] += 1

    return {
        "total_events": len(events),
        "successful_logins": successful,
        "failed_logins": failed,
        "unique_ips": len(unique_ips),
        "failed_by_ip": dict(failed_by_ip.most_common())
    }


def print_summary(summary):
    print("=" * 50)
    print("SENTINEL - Security Log Analyzer")
    print("=" * 50)

    print(f"Total SSH login events: {summary['total_events']}")
    print(f"Successful logins:      {summary['successful_logins']}")
    print(f"Failed logins:          {summary['failed_logins']}")
    print(f"Unique IP addresses:    {summary['unique_ips']}")

    print("\nFailed login attempts by IP:")
    print("-" * 50)

    for ip, count in summary["failed_by_ip"].items():
        print(f"{ip:<20} {count} attempts")

    print("=" * 50)


def detect_threats(summary, threshold=5):
    alerts = []

    for ip, count in summary["failed_by_ip"].items():

        if count >= threshold:
            alerts.append({
                "rule_id": "RULE-001",
                "severity": "HIGH",
                "type": "Possible Brute Force",
                "ip": ip,
                "failed_attempts": count
            })

        elif count >= 3:
            alerts.append({
                "rule_id": "RULE-002",
                "severity": "MEDIUM",
                "type": "Multiple Failed Logins",
                "ip": ip,
                "failed_attempts": count
            })

    return alerts


def print_alerts(alerts):
    print("\nSECURITY ALERTS")
    print("=" * 50)

    if not alerts:
        print("No suspicious activity detected.")
        return

    for alert in alerts:
        print(f"[{alert['severity']}] {alert['type']}")
        print(f"Rule ID:         {alert['rule_id']}")
        print(f"Source IP:       {alert['ip']}")
        print(f"Failed attempts: {alert['failed_attempts']}")
        print("-" * 50)

    print(f"Total alerts: {len(alerts)}")


def export_json(summary, alerts, output_dir):
    output_path = Path(output_dir) / "summary.json"

    report = {
        "summary": summary,
        "alerts": alerts
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"JSON report saved: {output_path}")


def export_csv(alerts, output_dir):
    output_path = Path(output_dir) / "alerts.csv"

    fields = [
        "rule_id",
        "severity",
        "type",
        "ip",
        "failed_attempts"
    ]

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(alerts)

    print(f"CSV report saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Sentinel - SSH Security Log Analyzer"
    )

    parser.add_argument(
        "-f", "--file",
        default="data/auth.log",
        help="Path to the SSH log file"
    )

    parser.add_argument(
        "-t", "--threshold",
        type=int,
        default=5,
        help="Failed login threshold for HIGH alerts"
    )

    parser.add_argument(
        "--export",
        choices=["json", "csv", "all"],
        help="Export analysis results"
    )

    parser.add_argument(
        "-o", "--output",
        default="reports",
        help="Output directory for reports"
    )

    args = parser.parse_args()

    if args.threshold < 3:
        parser.error("Threshold must be at least 3")

    try:
        events = parse_log(args.file)

    except OSError as error:
        parser.exit(1, f"Error: {error}\n")

    summary = analyze_events(events)
    alerts = detect_threats(summary, args.threshold)

    print_summary(summary)
    print_alerts(alerts)

    if args.export:
        try:
            Path(args.output).mkdir(
                parents=True,
                exist_ok=True
            )

            print("\nEXPORT RESULTS")
            print("=" * 50)

            if args.export in ["json", "all"]:
                export_json(summary, alerts, args.output)

            if args.export in ["csv", "all"]:
                export_csv(alerts, args.output)

        except OSError as error:
            parser.exit(1, f"Export error: {error}\n")


if __name__ == "__main__":
    main()
