"""Garmin Connect MCP Server for fitness and recovery data."""

import json
from datetime import date, datetime, timedelta

from mcp.server.fastmcp import FastMCP

from garmin_mcp.client import get_client


mcp = FastMCP("garmin")


def _serialize(obj):
    """JSON-serialize Garmin API responses."""
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    if hasattr(obj, "__dict__"):
        return obj.__dict__
    return str(obj)


def _to_json(data) -> str:
    return json.dumps(data, default=_serialize, indent=2)


# --- Activity Tools ---


@mcp.tool()
def get_activities(start: int = 0, limit: int = 10) -> str:
    """Get recent activities (runs, rides, swims, etc.) with summary stats."""
    client = get_client()
    activities = client.get_activities(start, limit)
    return _to_json(activities)


@mcp.tool()
def get_activity_details(activity_id: str) -> str:
    """Get detailed data for a specific activity including splits, HR zones, pace."""
    client = get_client()
    details = client.get_activity(activity_id)
    return _to_json(details)


@mcp.tool()
def get_activity_hr_zones(activity_id: str) -> str:
    """Get heart rate zone breakdown for an activity."""
    client = get_client()
    zones = client.get_activity_hr_in_timezones(activity_id)
    return _to_json(zones)


@mcp.tool()
def get_activity_splits(activity_id: str) -> str:
    """Get split data (per km/mile) for an activity."""
    client = get_client()
    splits = client.get_activity_splits(activity_id)
    return _to_json(splits)


# --- Daily Health & Recovery ---


@mcp.tool()
def get_stats_today() -> str:
    """Get today's daily summary: steps, calories, HR, stress, body battery."""
    client = get_client()
    stats = client.get_stats(date.today().isoformat())
    return _to_json(stats)


@mcp.tool()
def get_stats_for_date(target_date: str) -> str:
    """Get daily summary for a specific date (YYYY-MM-DD format)."""
    client = get_client()
    stats = client.get_stats(target_date)
    return _to_json(stats)


@mcp.tool()
def get_heart_rate(target_date: str = "") -> str:
    """Get heart rate data for a date. Includes resting HR and HR over time."""
    client = get_client()
    d = target_date or date.today().isoformat()
    hr = client.get_heart_rates(d)
    return _to_json(hr)


@mcp.tool()
def get_stress(target_date: str = "") -> str:
    """Get stress level data for a date. Lower is better for recovery."""
    client = get_client()
    d = target_date or date.today().isoformat()
    stress = client.get_stress_data(d)
    return _to_json(stress)


@mcp.tool()
def get_body_battery(target_date: str = "") -> str:
    """Get Body Battery data showing energy levels throughout the day."""
    client = get_client()
    d = target_date or date.today().isoformat()
    battery = client.get_body_battery(d)
    return _to_json(battery)


@mcp.tool()
def get_respiration(target_date: str = "") -> str:
    """Get respiration rate data for a date."""
    client = get_client()
    d = target_date or date.today().isoformat()
    resp = client.get_respiration_data(d)
    return _to_json(resp)


@mcp.tool()
def get_spo2(target_date: str = "") -> str:
    """Get blood oxygen (SpO2) data for a date."""
    client = get_client()
    d = target_date or date.today().isoformat()
    spo2 = client.get_spo2_data(d)
    return _to_json(spo2)


# --- Sleep ---


@mcp.tool()
def get_sleep(target_date: str = "") -> str:
    """Get sleep data: duration, phases (deep/light/REM), sleep score."""
    client = get_client()
    d = target_date or date.today().isoformat()
    sleep = client.get_sleep_data(d)
    return _to_json(sleep)


# --- HRV (Heart Rate Variability) ---


@mcp.tool()
def get_hrv(target_date: str = "") -> str:
    """Get HRV data. Higher HRV generally indicates better recovery."""
    client = get_client()
    d = target_date or date.today().isoformat()
    hrv = client.get_hrv_data(d)
    return _to_json(hrv)


# --- Training Status & Load ---


@mcp.tool()
def get_training_status(target_date: str = "") -> str:
    """Get training status (productive, recovery, overreaching, etc.)."""
    client = get_client()
    d = target_date or date.today().isoformat()
    status = client.get_training_status(d)
    return _to_json(status)


@mcp.tool()
def get_training_readiness(target_date: str = "") -> str:
    """Get training readiness score (0-100). Factors in sleep, recovery, training load."""
    client = get_client()
    d = target_date or date.today().isoformat()
    readiness = client.get_training_readiness(d)
    return _to_json(readiness)


@mcp.tool()
def get_max_metrics(target_date: str = "") -> str:
    """Get VO2 max and other performance metrics."""
    client = get_client()
    d = target_date or date.today().isoformat()
    metrics = client.get_max_metrics(d)
    return _to_json(metrics)


# --- Weekly/Range Summaries ---


@mcp.tool()
def get_steps_weekly() -> str:
    """Get daily step counts for the past 7 days."""
    client = get_client()
    end = date.today()
    start = end - timedelta(days=7)
    steps = client.get_daily_steps(start.isoformat(), end.isoformat())
    return _to_json(steps)


@mcp.tool()
def get_stats_range(start_date: str, end_date: str) -> str:
    """Get daily stats for a date range (max 30 days). Format: YYYY-MM-DD."""
    client = get_client()
    stats = client.get_stats(start_date, end_date)
    return _to_json(stats)


# --- Body Composition ---


@mcp.tool()
def get_body_composition(target_date: str = "") -> str:
    """Get body composition data (weight, BMI, body fat %, muscle mass)."""
    client = get_client()
    d = target_date or date.today().isoformat()
    body = client.get_body_composition(d)
    return _to_json(body)


@mcp.tool()
def get_weigh_ins(start_date: str = "", end_date: str = "") -> str:
    """Get weight measurements for a date range."""
    client = get_client()
    end = end_date or date.today().isoformat()
    start = start_date or (date.today() - timedelta(days=30)).isoformat()
    weights = client.get_weigh_ins(start, end)
    return _to_json(weights)


# --- Device Info ---


@mcp.tool()
def get_devices() -> str:
    """Get list of connected Garmin devices."""
    client = get_client()
    devices = client.get_devices()
    return _to_json(devices)


# --- Activity Extended ---


@mcp.tool()
def get_activity_exercise_sets(activity_id: str) -> str:
    """Get exercise sets for a strength activity: sets, reps, weight, rest time."""
    client = get_client()
    sets = client.get_activity_exercise_sets(activity_id)
    return _to_json(sets)


@mcp.tool()
def get_activity_weather(activity_id: str) -> str:
    """Get weather conditions during an activity (temp, humidity, wind)."""
    client = get_client()
    weather = client.get_activity_weather(activity_id)
    return _to_json(weather)


@mcp.tool()
def get_activities_by_date(start_date: str, end_date: str = "", activity_type: str = "") -> str:
    """Get activities between dates, optionally filtered by type (running, swimming, strength_training, etc.)."""
    client = get_client()
    end = end_date or None
    atype = activity_type or None
    activities = client.get_activities_by_date(start_date, end, atype)
    return _to_json(activities)


@mcp.tool()
def get_activity_typed_splits(activity_id: str) -> str:
    """Get categorized split data for an activity (active vs rest splits)."""
    client = get_client()
    splits = client.get_activity_typed_splits(activity_id)
    return _to_json(splits)


# --- Training & Performance ---


@mcp.tool()
def get_race_predictions(start_date: str = "", end_date: str = "") -> str:
    """Get predicted race times for 5K, 10K, half marathon, and marathon."""
    client = get_client()
    start = start_date or None
    end = end_date or None
    predictions = client.get_race_predictions(start, end)
    return _to_json(predictions)


@mcp.tool()
def get_fitnessage(target_date: str = "") -> str:
    """Get fitness age compared to chronological age with component breakdown."""
    client = get_client()
    d = target_date or date.today().isoformat()
    age = client.get_fitnessage_data(d)
    return _to_json(age)


@mcp.tool()
def get_endurance_score(start_date: str = "", end_date: str = "") -> str:
    """Get endurance score with classification level and weekly breakdown."""
    client = get_client()
    start = start_date or (date.today() - timedelta(days=30)).isoformat()
    end = end_date or None
    score = client.get_endurance_score(start, end)
    return _to_json(score)


@mcp.tool()
def get_hill_score(start_date: str = "", end_date: str = "") -> str:
    """Get hill score with strength/endurance breakdown and daily scores."""
    client = get_client()
    start = start_date or (date.today() - timedelta(days=30)).isoformat()
    end = end_date or None
    score = client.get_hill_score(start, end)
    return _to_json(score)


@mcp.tool()
def get_progress_summary(start_date: str, end_date: str, metric: str = "distance") -> str:
    """Get progress for a metric between dates. Metrics: distance, duration, elevationGain, calories."""
    client = get_client()
    progress = client.get_progress_summary_between_dates(start_date, end_date, metric)
    return _to_json(progress)


@mcp.tool()
def get_personal_record() -> str:
    """Get all personal records across activity types (fastest 5K, longest run, etc.)."""
    client = get_client()
    records = client.get_personal_record()
    return _to_json(records)


@mcp.tool()
def get_lactate_threshold() -> str:
    """Get latest lactate threshold for speed, heart rate, and power."""
    client = get_client()
    lt = client.get_lactate_threshold(latest=True)
    return _to_json(lt)


# --- Workouts ---


@mcp.tool()
def get_workouts(start: int = 0, limit: int = 20) -> str:
    """Get saved workouts from your library."""
    client = get_client()
    workouts = client.get_workouts(start, limit)
    return _to_json(workouts)


@mcp.tool()
def get_workout_by_id(workout_id: str) -> str:
    """Get detailed workout structure including segments and steps."""
    client = get_client()
    workout = client.get_workout_by_id(workout_id)
    return _to_json(workout)


# --- Health Extended ---


@mcp.tool()
def get_blood_pressure(start_date: str = "", end_date: str = "") -> str:
    """Get blood pressure readings for a date range."""
    client = get_client()
    start = start_date or (date.today() - timedelta(days=30)).isoformat()
    end = end_date or None
    bp = client.get_blood_pressure(start, end)
    return _to_json(bp)


@mcp.tool()
def get_hydration(target_date: str = "") -> str:
    """Get hydration tracking data for a date (water intake in mL)."""
    client = get_client()
    d = target_date or date.today().isoformat()
    hydration = client.get_hydration_data(d)
    return _to_json(hydration)


@mcp.tool()
def get_body_battery_events(target_date: str = "") -> str:
    """Get body battery drain/charge events (what caused energy changes)."""
    client = get_client()
    d = target_date or date.today().isoformat()
    events = client.get_body_battery_events(d)
    return _to_json(events)


@mcp.tool()
def get_steps_data(target_date: str = "") -> str:
    """Get detailed step data in 15-minute intervals for a date."""
    client = get_client()
    d = target_date or date.today().isoformat()
    steps = client.get_steps_data(d)
    return _to_json(steps)


@mcp.tool()
def get_weekly_stress(end_date: str = "", weeks: int = 4) -> str:
    """Get weekly stress aggregates. Default last 4 weeks."""
    client = get_client()
    end = end_date or date.today().isoformat()
    stress = client.get_weekly_stress(end, weeks)
    return _to_json(stress)


@mcp.tool()
def get_weekly_intensity_minutes(start_date: str = "", end_date: str = "") -> str:
    """Get weekly intensity minutes (moderate + vigorous) vs WHO target of 150 min."""
    client = get_client()
    end = end_date or date.today().isoformat()
    start = start_date or (date.today() - timedelta(days=28)).isoformat()
    minutes = client.get_weekly_intensity_minutes(start, end)
    return _to_json(minutes)


@mcp.tool()
def get_morning_training_readiness(target_date: str = "") -> str:
    """Get morning-specific training readiness assessment."""
    client = get_client()
    d = target_date or date.today().isoformat()
    readiness = client.get_morning_training_readiness(d)
    return _to_json(readiness)


@mcp.tool()
def get_rhr_day(target_date: str = "") -> str:
    """Get detailed resting heart rate data for a specific day."""
    client = get_client()
    d = target_date or date.today().isoformat()
    rhr = client.get_rhr_day(d)
    return _to_json(rhr)


def main():
    mcp.run()


if __name__ == "__main__":
    main()
