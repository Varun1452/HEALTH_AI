from datetime import datetime


def parse_date(date_str: str):
    """
    Converts YYYY-MM-DD string to datetime
    """
    return datetime.strptime(date_str, "%Y-%m-%d")


def sort_data_by_date(data: list):
    """
    Sorts list of daily health records by date
    """
    return sorted(data, key=lambda x: parse_date(x["date"]))
