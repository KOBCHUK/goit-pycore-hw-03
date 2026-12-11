import re


def normalize_phone(phone_number):
    if not isinstance(phone_number, str):
        return ""

    cleaned = phone_number.strip()
    has_plus = cleaned.startswith("+")

    digits = re.sub(r"\D","",cleaned)

    if not  digits:
        return ""

    if has_plus:
        normalized = f"+{digits}"
    elif digits.startswith("380"):
        normalized = f"+{digits}"
    else:
        normalized = f"+38{digits}"

    if len(normalized) != 13 or not normalized.startswith("+380"):
        return ""

    return normalized

if __name__ == "__main__":
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)

    print("Некоректний номер:", repr(normalize_phone("abc-123")))
    print("Порожній рядок:", repr(normalize_phone("   ")))