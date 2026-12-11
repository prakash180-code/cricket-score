# Live Cricket Score Extractor

A Python automation project using Playwright to extract live cricket scores from Cricbuzz.

## Project Overview

This script:
- Opens Cricbuzz using Playwright.
- Waits for the live cricket score element.
- Extracts the match name and scores.
- Prints the extracted information in the terminal.
- Saves a screenshot as `score.png`.

## Technologies Used
- Python
- Playwright
- Chromium

## Installation

Install Playwright:

```bash
pip install playwright
playwright install chromium
```

## Execution

Run the script:

```bash
python cricbuzz_score.py
```

## Testing Results

| Test | Result |
|---|---|
| Headed mode | Successful |
| Score extraction | Successful |
| Screenshot generation | Successful |
| Headless mode | Access Denied |

### Headless Testing

Cricbuzz returned an Access Denied response during headless execution.

The website's security layer appears to be restricting the automated request.

The script handles this condition gracefully and saves a diagnostic screenshot.

## Project Files

- `cricbuzz_score.py` – Main Python script.
- `score.png` – Successful live-score screenshot.
- `debug_headless.png` – Diagnostic screenshot.

## Author

Python Playwright Assignment – Week 1, Day 3.