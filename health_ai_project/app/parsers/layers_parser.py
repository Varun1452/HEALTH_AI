import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime


def parse_layers_xml(file_path: str):
    """
    Parses Apple Health export.xml and extracts
    Layers Watch daily data:
    - steps
    - active calories
    - average heart rate
    """

    daily_steps = defaultdict(int)
    daily_calories = defaultdict(float)
    daily_heart_rates = defaultdict(list)

    # Stream parse for large XML files
    for event, elem in ET.iterparse(file_path, events=("end",)):
        if elem.tag != "Record":
            continue

        source = elem.attrib.get("sourceName", "")
        record_type = elem.attrib.get("type")
        value = elem.attrib.get("value")
        start_date = elem.attrib.get("startDate")

        # ✅ Focus only on Layers Watch
        if "Layers" not in source:
            elem.clear()
            continue

        if not start_date or not value:
            elem.clear()
            continue

        date = _extract_date(start_date)

        # Steps
        if record_type == "HKQuantityTypeIdentifierStepCount":
            daily_steps[date] += int(float(value))

        # Active Calories
        elif record_type == "HKQuantityTypeIdentifierActiveEnergyBurned":
            daily_calories[date] += float(value)

        # Heart Rate
        elif record_type == "HKQuantityTypeIdentifierHeartRate":
            daily_heart_rates[date].append(float(value))

        elem.clear()

    # Build final daily records
    result = []

    all_dates = set(
        list(daily_steps.keys())
        + list(daily_calories.keys())
        + list(daily_heart_rates.keys())
    )

    for date in sorted(all_dates):
        heart_rates = daily_heart_rates.get(date, [])

        avg_hr = (
            round(sum(heart_rates) / len(heart_rates), 1)
            if heart_rates else 0
        )

        result.append({
            "date": date,
            "steps": daily_steps.get(date, 0),
            "calories": round(daily_calories.get(date, 0), 2),
            "avg_heart_rate": avg_hr
        })

    return result


def _extract_date(apple_datetime: str):
    """
    Converts Apple Health datetime to YYYY-MM-DD
    Example:
    2025-09-22 20:59:59 +0530 → 2025-09-22
    """
    return datetime.strptime(
        apple_datetime.split(" +")[0],
        "%Y-%m-%d %H:%M:%S"
    ).strftime("%Y-%m-%d")
