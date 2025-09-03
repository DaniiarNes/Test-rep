
def print_name(name="Bob"):
    """Функция для чего-то там"""
    a = f"Привет {name}!"
    return a

# *args
def print_name(*names):
    """Функция для чего-то там"""
    for i in names:
        print(i)

# print_name("Aa", "Bb", "Cc")

# **kwargs
# first_name="Bob"
# last_name="Tompson"

def my_func(**kwargs):
    """Функция для чего-то там"""
    print(f"Имя пользователя - {kwargs["first_name"]}, фамилия - {kwargs["last_name"]}")

my_func(first_name="Bob", last_name="Tompson", age=3)

def print_name(first_name, last_name):
    """Функция для чего-то там"""
    a = f"Привет {first_name}!"
    print(a)

print_name(first_name="Bob", last_name="Tompson")

# Рекурсия
def factorial(digit):
    if digit == 1:
        return 1
    return digit * (factorial(digit-1))

print(factorial(15))


