from datetime import datetime


def get_days_from_today(date_str):
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        current_date = datetime.today().date()
        return (current_date - target_date).days
    except (ValueError, TypeError):
        return None


if __name__ == "__main__":
    print(get_days_from_today("2020-10-09"))
    print(get_days_from_today("2027-10-09"))
    print(get_days_from_today("2026-12-11"))
    print(get_days_from_today("11.12.2026"))
    print(get_days_from_today("2026-02-30"))
