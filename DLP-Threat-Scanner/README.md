# DLP and Cyber Threat Scanner

## Problem Solved

This beginner-level Python project demonstrates a simple way to inspect text entered by a user for predefined sensitive-data patterns and cyber-threat keywords.

It creates an audit log, masks matching sensitive-data patterns, replaces matching threat keywords, and reports a basic violation score.

## Features

- Accepts a text payload from the user.
- Records the original input in `raw_audit_log.txt`.
- Searches for predefined sensitive-data patterns such as `password`, `api_key`, and `credit_card`.
- Replaces matching sensitive-data patterns with hash characters.
- Searches for predefined threat keywords such as `phishing`, `malware`, and `ransomware`.
- Replaces detected threat keywords with `[BLOCKED_THREAT]`.
- Saves the processed text in `user_data_clean.txt`.
- Displays a violation score and a simple policy decision.

## Project Structure

```
DLP-Threat-Scanner/
├── main.py
└── README.md
```

## Requirements

- Python 3
- No external libraries are required. The project uses Python's built-in `random` module.

## How to Run

1. Open a terminal in this project folder.
2. Run:

   ```bash
   python main.py
   ```

3. Enter the text payload when prompted.
4. Check the terminal for the audit summary.
5. Open `raw_audit_log.txt` to see the recorded input and `user_data_clean.txt` to see the processed output.

## Important Notes

- This is an educational project and a beginner-level demonstration, not a production Data Loss Prevention (DLP) or antivirus solution.
- Detection is based on simple, case-sensitive keyword matching. It does not understand context and may miss variations of a keyword.
- The audit log stores the original input as plain text. Do not enter real passwords, API keys, bank details, or other confidential information.
- The output file is overwritten each time the program runs, while new entries are appended to the audit log.
- The program's masking and keyword checks are basic examples and should not be relied on to secure real data.

## Learning Goals

This project is part of my ongoing journey in Python programming and cybersecurity. I plan to improve it as I learn more about data protection, threat detection, and secure programming.
