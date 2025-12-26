from datetime import datetime, timedelta


def _sort_by_date(data):
    return sorted(
        data,
        key=lambda x: datetime.strptime(x["date"], "%Y-%m-%d")
    )


def get_last_20_days_data(data):
    """
    Returns last 20 days (used for user baseline comparison)
    """
    sorted_data = _sort_by_date(data)
    return sorted_data[-20:]


def get_last_7_days_data(data):
    """
    Returns last 7 days (used for normal comparison)
    """
    sorted_data = _sort_by_date(data)
    return sorted_data[-7:]
