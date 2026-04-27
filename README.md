# AI Cloud Log Analyzer

## Overview
AI-powered cloud log analyzer for infrastructure troubleshooting.

This tool reads cloud logs, analyzes errors using LLMs, and generates structured troubleshooting guidance.

## Features

- Reads logs from file
- Filters error logs
- AI-powered root cause explanation
- Service impact identification
- Troubleshooting recommendations
- Saves output to report file

## Tech Stack

- Python
- Google Gemini API
- Linux (WSL)

## Project Structure

```text
log_explainer.py
sample_logs.txt
requirements.txt
README.md
.gitignore
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Set API key:

```bash
export GEMINI_API_KEY="your_key"
```

Run:

```bash
python3 log_explainer.py
```

## Example Input

ERROR: nova service down

## Example Output

Cause:
Nova service unavailable

Affected Service:
OpenStack Nova

Troubleshooting Steps:
1. Check service status
2. Restart service
3. Check logs

## Future Improvements

- Iterative troubleshooting
- Kubernetes log support
- Incident RCA generation

## Author

Sahar Liaqat
Cloud Engineer transitioning into AI Infrastructure
