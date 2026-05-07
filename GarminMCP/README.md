# Garmin MCP Server

MCP (Model Context Protocol) server that connects your Garmin fitness data to AI coding assistants. Query your activities, sleep, HRV, training status, race predictions, and 30+ other metrics through natural language.

Works with any MCP-compatible client: Claude Code, Amazon Q CLI (Kiro), OpenAI Codex, Cursor, Windsurf, and more.

## Prerequisites

- Python 3.11+
- A Garmin Connect account with an active Garmin device syncing data
- An MCP-compatible AI client (see [Client Setup](#client-setup) below)

## Installation

### From source

```bash
git clone https://github.com/youruser/GarminMCP.git
cd GarminMCP
pip install -e .
```

### With uv (faster)

```bash
git clone https://github.com/youruser/GarminMCP.git
cd GarminMCP
uv pip install -e .
```

## Authentication

Run the one-time auth command to store OAuth tokens:

```bash
garmin-mcp-auth
```

This prompts for your Garmin Connect email and password, then stores OAuth tokens at `~/.garminconnect/`. Tokens are valid for approximately 6 months before re-authentication is needed.

You can also pass credentials via environment variables:

```bash
GARMIN_EMAIL=you@example.com GARMIN_PASSWORD=secret garmin-mcp-auth
```

### Troubleshooting auth

| Problem | Fix |
|---------|-----|
| HTTP 429 (rate limited) | Wait 15 minutes, then retry |
| MFA / 2FA prompt | Log in via browser first to complete the challenge, then retry CLI auth |
| Tokens expired | Re-run `garmin-mcp-auth` |

## Client Setup

### Claude Code (CLI / Desktop / IDE extensions)

```bash
claude mcp add garmin -- garmin-mcp
```

Or add manually to `.claude/settings.local.json` in your project:

```json
{
  "mcpServers": {
    "garmin": {
      "command": "garmin-mcp"
    }
  }
}
```

Verify it's connected:

```bash
claude mcp list
```

Then in Claude Code you can ask things like:
- "What are my race predictions?"
- "How did I sleep last night?"
- "Show my running activities this month"
- "What's my training readiness today?"
- "Compare my VO2 max over the last 3 months"

### Kiro (Amazon Q Developer CLI)

Add to your MCP configuration file (`~/.kiro/mcp.json` or project-level `.kiro/mcp.json`):

```json
{
  "mcpServers": {
    "garmin": {
      "command": "garmin-mcp",
      "args": []
    }
  }
}
```

Example prompts in Kiro:
- "Pull my last 10 runs and summarize my pace trend"
- "Am I recovered enough to train today?"

### OpenAI Codex

Add to your Codex MCP config (`~/.codex/mcp.json`):

```json
{
  "mcpServers": {
    "garmin": {
      "command": "garmin-mcp"
    }
  }
}
```

### Cursor / Windsurf / Continue

Add to your MCP settings (typically `~/.cursor/mcp.json` or workspace settings):

```json
{
  "mcpServers": {
    "garmin": {
      "command": "garmin-mcp"
    }
  }
}
```

### Claude Desktop App

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

```json
{
  "mcpServers": {
    "garmin": {
      "command": "garmin-mcp"
    }
  }
}
```

### Generic MCP client

The server uses stdio transport. Launch it with:

```bash
garmin-mcp
```

Any MCP client that supports stdio-based servers can connect by spawning this process.

## Available Tools

### Activities

| Tool | Description |
|------|-------------|
| `get_activities` | Recent activities with summary stats (distance, pace, HR) |
| `get_activity_details` | Full data for a specific activity |
| `get_activities_by_date` | Activities between dates, optionally filtered by type |
| `get_activity_hr_zones` | Heart rate zone breakdown for an activity |
| `get_activity_splits` | Per-km/mile splits for an activity |
| `get_activity_typed_splits` | Categorized splits (active vs rest) |
| `get_activity_exercise_sets` | Sets, reps, weight for strength activities |
| `get_activity_weather` | Weather conditions during an activity |

### Daily Health

| Tool | Description |
|------|-------------|
| `get_stats_today` | Today's steps, calories, HR, stress, body battery |
| `get_stats_for_date` | Daily summary for any date |
| `get_stats_range` | Daily stats for a date range (max 30 days) |
| `get_heart_rate` | HR data including resting heart rate |
| `get_rhr_day` | Detailed resting heart rate for a day |
| `get_stress` | Stress levels throughout the day |
| `get_body_battery` | Energy levels throughout the day |
| `get_body_battery_events` | What caused energy drain/charge events |
| `get_respiration` | Respiration rate data |
| `get_spo2` | Blood oxygen (SpO2) data |
| `get_hydration` | Water intake tracking |
| `get_blood_pressure` | Blood pressure readings |
| `get_steps_data` | Step counts in 15-minute intervals |
| `get_steps_weekly` | Daily step counts for the past 7 days |

### Sleep & Recovery

| Tool | Description |
|------|-------------|
| `get_sleep` | Sleep duration, phases (deep/light/REM), sleep score |
| `get_hrv` | Heart rate variability (recovery indicator) |
| `get_training_readiness` | Readiness score 0-100 (sleep, recovery, load) |
| `get_morning_training_readiness` | Morning-specific readiness assessment |
| `get_training_status` | Status: productive, recovery, overreaching, etc. |

### Performance & Predictions

| Tool | Description |
|------|-------------|
| `get_max_metrics` | VO2 max and performance metrics |
| `get_race_predictions` | Predicted 5K, 10K, half marathon, marathon times |
| `get_personal_record` | All personal records across activity types |
| `get_fitnessage` | Fitness age vs chronological age |
| `get_endurance_score` | Endurance score with classification |
| `get_hill_score` | Hill strength/endurance breakdown |
| `get_lactate_threshold` | Lactate threshold for speed, HR, power |
| `get_progress_summary` | Progress for a metric between dates |

### Intensity & Stress

| Tool | Description |
|------|-------------|
| `get_weekly_stress` | Weekly stress aggregates (default 4 weeks) |
| `get_weekly_intensity_minutes` | Moderate + vigorous minutes vs WHO 150 min target |

### Body Composition

| Tool | Description |
|------|-------------|
| `get_body_composition` | Weight, BMI, body fat %, muscle mass |
| `get_weigh_ins` | Weight measurements over a date range |

### Workouts & Devices

| Tool | Description |
|------|-------------|
| `get_workouts` | Saved workouts from your library |
| `get_workout_by_id` | Detailed workout structure (segments, steps) |
| `get_devices` | Connected Garmin devices |

## Example Conversations

### Training planning

> **You:** I have a 25km race in July. Based on my recent runs and fitness, give me a training plan.
>
> **AI:** *Fetches your activities, VO2 max, race predictions, and training status, then builds a periodized plan based on your actual fitness level.*

### Recovery check

> **You:** Should I do a hard workout today?
>
> **AI:** *Checks your training readiness (72), HRV (below baseline), sleep score (68), and body battery (45). Recommends an easy session instead.*

### Performance tracking

> **You:** How has my running improved since January?
>
> **AI:** *Pulls all running activities since January, compares pace, HR at similar efforts, and VO2 max trend. Shows improvement or plateau.*

## Architecture

```
garmin-mcp (stdio)
    |
    +-- server.py      FastMCP server with 35+ tool definitions
    +-- client.py      Garmin Connect API wrapper (token-based auth)
    +-- auth.py        One-time OAuth login flow
    |
    ~/.garminconnect/  Stored OAuth tokens (auto-refreshed)
```

The server uses the `garminconnect` Python library to communicate with Garmin's API and the `mcp` library (FastMCP) to expose tools via the Model Context Protocol over stdio.

## Platform Support

| Platform | Status |
|----------|--------|
| macOS | Fully supported |
| Linux | Fully supported |
| Windows | Supported (use `python -m garmin_mcp.server` if PATH issues) |

## Dependencies

| Package | Purpose |
|---------|---------|
| `mcp[cli]` >= 1.0.0 | MCP protocol server framework |
| `garminconnect` >= 0.3.0 | Garmin Connect API client |

## License

MIT
