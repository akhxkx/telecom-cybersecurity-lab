# Sentinel - Security Log Analyzer

## Overview

Sentinel is a Python command-line tool for analyzing SSH authentication logs. I created this project to practice Python, log analysis and basic security monitoring.

The tool reads SSH logs, collects login statistics and generates alerts based on failed login attempts.

This project is part of my NovaTel cybersecurity lab.

## Features

- SSH log parsing using regular expressions
- Successful and failed login statistics
- Unique IP address counting
- Failed login attempts grouped by IP
- Basic detection rules
- Configurable detection threshold
- JSON and CSV report export
- Command-line arguments
- Error handling
- Automated tests

## Technologies

- Python 3
- Linux / Ubuntu
- Regular Expressions
- argparse
- collections
- JSON and CSV
- unittest
- Git

## Project Structure

```text
02-security-log-analyzer/
├── data/
│   └── auth.log
├── reports/
│   ├── alerts.csv
│   └── summary.json
├── screenshots/
├── tests/
│   └── test_sentinel.py
├── README.md
├── requirements.txt
└── sentinel.py
```

## Requirements

Python 3 is required. The project uses only the Python standard library, so no additional packages are needed.

## Usage

Run the analyzer:

```bash
python3 sentinel.py
```

Analyze a specific log file:

```bash
python3 sentinel.py --file data/auth.log
```

Set a custom detection threshold:

```bash
python3 sentinel.py --threshold 5
```

Export reports:

```bash
python3 sentinel.py --export all
```

Display available commands:

```bash
python3 sentinel.py --help
```

## Detection Rules

| Rule ID | Description | Condition | Severity |
|---|---|---|---|
| RULE-001 | Possible Brute Force | 5 or more failed logins by default | HIGH |
| RULE-002 | Multiple Failed Logins | 3 or 4 failed logins by default | MEDIUM |

These rules are based on the number of failed login attempts from each IP address.

## Analysis Results

I tested the tool using a synthetic SSH log file.

| Metric | Result |
|---|---:|
| Total log lines | 20 |
| Parsed SSH login events | 18 |
| Successful logins | 5 |
| Failed logins | 13 |
| Unique IP addresses | 5 |
| Security alerts | 2 |

The analyzer generated one HIGH alert and one MEDIUM alert.

### Sentinel Output

![Sentinel Analysis](screenshots/01-sentinel-analysis.png)

## Exported Reports

Sentinel supports two report formats:

- JSON - contains analysis statistics and security alerts.
- CSV - contains security alerts in a table format.

![Exported Reports](screenshots/02-exported-reports.png)

Example reports:

- [JSON Report](reports/summary.json)
- [CSV Report](reports/alerts.csv)

## Testing

I used the Python unittest library to test log parsing, statistics, detection rules, empty input and report export.

Run the tests:

```bash
python3 -m unittest discover -s tests -v
```

All 10 tests passed successfully.

![Unit Tests](screenshots/03-unit-tests.png)

## What I Learned

During this project, I practiced:

- Reading and processing log files with Python
- Extracting data using regular expressions
- Working with dictionaries, sets and counters
- Creating basic security detection rules
- Building command-line tools
- Handling errors
- Exporting structured reports
- Writing automated tests

## Limitations

The current version supports a limited SSH log format. Detection rules count failed attempts across the entire log file without using time windows.

An alert does not confirm an attack and requires further investigation.

In the future, I would like to add time-based detection, support for more log formats and integration with SIEM tools.

## Disclaimer

This project uses synthetic logs and fictional infrastructure for educational purposes.