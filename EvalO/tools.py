from datetime import datetime


def str_to_date(str_obj: str) -> datetime:
    return datetime.strptime(str_obj, '%Y-%m-%d').date()
