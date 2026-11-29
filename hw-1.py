# Задание 1. Базовые функции (разминка)


def say_bye(name):
    print(f"Пока, {name}!")


say_bye("Анна")
say_bye(name="Вова")

# Задание 2. Функция с параметрами по умолчанию


def order_pizza(size="средняя", topping="сыр"):
    print(f"Заказ: пицца {size}, топпинг: {topping}")


order_pizza()
order_pizza(size="большая")
order_pizza(size="маленькая", topping="сыр, грибы")

# Задание 3. Возврат значения

# get - return
# print, show, say - print
# is, check - return bool (check_age(age), is_adult(age))


def get_min(a, b):
    if a > b:
        return b

    return a


result = get_min(1, 2)

print(result)
print(get_min(b=3, a=4))
print(get_min(5, b=6))

# Задание 4. Практика с *args


def get_average(*numbers):
    length = len(numbers)

    total = 0

    for num in numbers:
        total += num  # total = total + num

    return total / length


result = get_average(1, 2, 3, 4, 5, 6, 7)

print(result)
