import random


def get_ticket_numbers(min_num, max_num, quantity):
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in (min_num, max_num, quantity)):
        return []
    if min_num < 1 or max_num > 1000 or min_num > max_num:
        return []
    if quantity < 1 or quantity > (max_num - min_num + 1):
        return []

    numbers = random.sample(range(min_num, max_num + 1), quantity)
    return sorted(numbers)


if __name__ == "__main__":
    lottery_numbers = get_ticket_numbers(1, 49, 6)
    print("Ваші лотерейні числа:", lottery_numbers)
    print("Некоректний min:", get_ticket_numbers(0, 49, 6))
    print("Некоректний max:", get_ticket_numbers(1, 1001, 6))
    print("min > max:", get_ticket_numbers(50, 10, 5))
    print("Забагато чисел для діапазону:", get_ticket_numbers(1, 5, 6))
    print("Нульова кількість:", get_ticket_numbers(1, 49, 0))
