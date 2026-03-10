# System Monitor

Corey's infrastructure health checker for OpenClaw and MTG Signal Bot.

## What it checks

- **OpenClaw Gateway** - Is the gateway running on port 18789?
- **Nodes** - Are both laptop and home-server nodes connected?
- **MTG Signal Bot** - Is the bot process running?

## Usage

```bash
python system_monitor.py
```

## Output

Shows green/red status for each component with a summary at the end.

## Requirements

- Python 3.7+
- `psutil` package (optional, for better process detection)

## Install

```bash
pip install psutil
```

## Schedule with Cron

Run automatically every 15 minutes:

```bash
# Windows Task Scheduler
schtasks /create /tn "System Monitor" /tr "python C:\path\to\system_monitor.py" /sc minute /mo 15
```

## License

MIT