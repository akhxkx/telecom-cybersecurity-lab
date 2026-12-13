
import unittest
import json
import csv
import tempfile

from pathlib import Path

from sentinel import (
    parse_line,
    parse_log,
    analyze_events,
    detect_threats,
    export_json,
    export_csv
)


class TestSentinel(unittest.TestCase):

    def test_successful_login(self):
        line = (
            "Dec 11 09:00:01 novatel-srv01 sshd[1001]: "
            "Accepted password for analyst from "
            "192.0.2.10 port 50101 ssh2"
        )

        event = parse_line(line)

        self.assertIsNotNone(event)
        self.assertEqual(event["event"], "Accepted")
        self.assertEqual(event["username"], "analyst")
        self.assertEqual(event["ip"], "192.0.2.10")

    def test_failed_login(self):
        line = (
            "Dec 11 09:15:01 novatel-srv01 sshd[1201]: "
            "Failed password for admin from "
            "192.0.2.50 port 51231 ssh2"
        )

        event = parse_line(line)

        self.assertIsNotNone(event)
        self.assertEqual(event["event"], "Failed")
        self.assertEqual(event["username"], "admin")
        self.assertEqual(event["ip"], "192.0.2.50")

    def test_invalid_user(self):
        line = (
            "Dec 11 09:20:01 novatel-srv01 sshd[1301]: "
            "Failed password for invalid user test from "
            "198.51.100.25 port 52001 ssh2"
        )

        event = parse_line(line)

        self.assertIsNotNone(event)
        self.assertEqual(event["username"], "test")
        self.assertEqual(event["event"], "Failed")

    def test_invalid_line(self):
        line = "This is not an SSH authentication event"

        self.assertIsNone(parse_line(line))

    def test_parse_log(self):
        events = parse_log("data/auth.log")

        self.assertEqual(len(events), 18)

    def test_analyze_events(self):
        events = parse_log("data/auth.log")
        summary = analyze_events(events)

        self.assertEqual(summary["total_events"], 18)
        self.assertEqual(summary["successful_logins"], 5)
        self.assertEqual(summary["failed_logins"], 13)
        self.assertEqual(summary["unique_ips"], 5)
        self.assertEqual(
            summary["failed_by_ip"]["192.0.2.50"], 8
        )

    def test_detect_threats(self):
        events = parse_log("data/auth.log")
        summary = analyze_events(events)
        alerts = detect_threats(summary)

        self.assertEqual(len(alerts), 2)
        self.assertEqual(alerts[0]["severity"], "HIGH")
        self.assertEqual(alerts[0]["ip"], "192.0.2.50")
        self.assertEqual(alerts[1]["severity"], "MEDIUM")
        self.assertEqual(alerts[1]["ip"], "198.51.100.25")

    def test_no_alerts(self):
        summary = {
            "failed_by_ip": {
                "192.0.2.10": 1
            }
        }

        alerts = detect_threats(summary)

        self.assertEqual(alerts, [])

    def test_empty_events(self):
        summary = analyze_events([])

        self.assertEqual(summary["total_events"], 0)
        self.assertEqual(summary["successful_logins"], 0)
        self.assertEqual(summary["failed_logins"], 0)
        self.assertEqual(summary["unique_ips"], 0)
        self.assertEqual(detect_threats(summary), [])

    def test_export_reports(self):
        events = parse_log("data/auth.log")
        summary = analyze_events(events)
        alerts = detect_threats(summary)

        with tempfile.TemporaryDirectory() as temp_dir:
            export_json(summary, alerts, temp_dir)
            export_csv(alerts, temp_dir)

            json_path = Path(temp_dir) / "summary.json"
            csv_path = Path(temp_dir) / "alerts.csv"

            self.assertTrue(json_path.exists())
            self.assertTrue(csv_path.exists())

            with open(json_path, encoding="utf-8") as file:
                report = json.load(file)

            self.assertEqual(report["summary"], summary)
            self.assertEqual(report["alerts"], alerts)

            with open(csv_path, encoding="utf-8") as file:
                rows = list(csv.DictReader(file))

            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["severity"], "HIGH")
            self.assertEqual(rows[0]["failed_attempts"], "8")


if __name__ == "__main__":
    unittest.main()
