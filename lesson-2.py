# def func():
#     x = float(input("Enter number: "))

#     print(x)


# func()  # x = 1.0
# func()  # x = 2.0
# func()  # x = 3.0

# x = 0  # global


# def func():
#     print(x)  # 0


# func()

# x = 0  # global


# def func():
#     x = 1  # local

#     print(x)  # 1


# func()

# print(x)  # 0

# x = 0  # global


# def func():
#     global x

#     x = 1  # global

#     print(x)  # 1


# func()

# print(x)  # 1


# def func(a):
#     print(a)


# func(1)  # a = 1
# func(2)  # a = 2
# func(3)  # a = 3

# full_name = None  # global


# def set_full_name(name, surname):
#     global full_name

#     full_name = name + " " + surname  # global


# set_full_name("Alex", "Smith")

# print(full_name)  # global

# full_name = None


# def get_full_name(name, surname):
#     return name + " " + surname


# full_name = get_full_name("Alex", "Smith")

# print(full_name)

is_auth = False


def auth(log, pswd):
    global is_auth

    if log == "alex2001" and pswd == "qwerty":
        is_auth = True

    else:
        is_auth = False


attempts = 3

while attempts != 0:
    print(f"У Вас осталось {attempts} попыток!")

    log = input("Введите логин: ")
    pswd = input("Введите пароль: ")

    auth(log, pswd)

    if is_auth:
        print("Добро пожаловать!")

        break

    else:
        print("Неверный логин или пароль!")

        attempts -= 1

else:
    print("Попытки закончились!")
