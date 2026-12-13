# def say_hi():  # say_hi = func
#     print("Hello!")


# say_hello = say_hi

# say_hi()
# say_hello()


# def auth(ok, fail):
#     log = input("Enter login: ")
#     pswd = input("Enter password: ")

#     if log == "alex2001" and pswd == "qwerty":
#         ok()

#     else:
#         fail()


# def welcome():
#     print("Welcome!")


# def forbidden():
#     print("Incorrect login or password!")


# def hello():
#     print("Добро пожаловать!")


# def try_again():
#     print("Повторите попытку!")


# # auth(ok=welcome, fail=forbidden)
# auth(hello, try_again)


# def say_hi():
#     print("Hello!")


# say_hi()

# say_hello = say_hi

# say_hi = lambda: print("Hello")

# say_hi()

# say_hello = say_hi

# say_hello()

# print_sum = lambda a, b: print(a + b)

# print_sum(1, 2)
# print_sum(100, 500)
# print_sum(-5, 3)


# def double(number):
#     return number * 2


# result = double(5)

# print(result)

# double = lambda number: number * 2  # return number * 2

# result = double(10)

# print(result)
# print(double(15))

# (lambda name: print(f"Hello, {name}!"))("Alex")

# result = (lambda number: number * 2)(5)

# print(result)


def ask(question, yes, no, error):
    answer = input(f"{question} + | -: ")

    if answer == "+":
        yes()

    elif answer == "-":
        no()

    else:
        error()


# ask(
#     question="Вы любите мороженое?",
#     yes=lambda: print("Отлично!"),
#     no=lambda: print("Очень жаль!"),
#     error=lambda: print("Некорректный ответ!"),
# )

ask(
    "Вам есть 18?",
    lambda: print("Добро пожаловать!"),
    lambda: print("Доступ запрещен!"),
    lambda: print("Ошибка!"),
)
