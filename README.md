# Log Analyzer

A small Python CLI tool that counts failed logins per user.

## Usage
python "Learning with Claude.py" sample_log.txt

## Example output
admin -> 3 failed attempts <-- Suspicious

## Limitations
- Only supports the format "login FAILED user=<name>"

## What I learned
- Used lists, dictionaries and functions to organize code.
- Used try/except so the program does not crash on a missing file.
- Fixed a bug where a function ignored its file name parameter.
- Learned not to trust input: lines with the wrong format are skipped.
- Learned the basics of Git: commit, .gitignore.
- Built with guidance from Claude; I wrote and debugged the code myself.

## Requirements
- Python 3

## Limitations
- Only supports the format "login FAILED user=<name>"
- Keyword search is case-sensitive
- Lines without "user=" are skipped and counted