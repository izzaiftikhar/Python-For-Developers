# ==========================================
# DAY 15 - HIGHER-ORDER FUNCTIONS
# ==========================================


# ==========================================
# PART 1: HIGHER-ORDER FUNCTIONS
# ==========================================

# A higher-order function is a function that:
#
# 1. Takes another function as a parameter
# OR
# 2. Returns another function


# ------------------------------------------
# Function as a parameter
# ------------------------------------------

def sum_numbers(*numbers):
    return sum(numbers)


def higher_order_function(function, values):
    summation = function(*values)
    return summation


result = higher_order_function(sum_numbers, [2, 3, 4, 5])

print("Sum:", result)


# ==========================================
# PART 2: FUNCTION AS A RETURN VALUE
# ==========================================

def square(n):
    return n ** 2


def cube(n):
    return n ** 3


def absolute(n):
    if n >= 0:
        return n
    else:
        return -n


def higher_order_function(function_type):
    if function_type == "square":
        return square

    elif function_type == "cube":
        return cube

    elif function_type == "absolute":
        return absolute


result = higher_order_function("square")
print("Square:", result(4))


result = higher_order_function("cube")
print("Cube:", result(5))


result = higher_order_function("absolute")
print("Absolute:", result(-5))


# ==========================================
# PART 3: CALCULATOR USING FUNCTIONS
# ==========================================

def add(a, b):
    return a + b


def product(a, b):
    return a * b


def calculator(operation, a, b):
    return operation(a, b)


print("Addition:", calculator(add, 3, 5))
print("Product:", calculator(product, 3, 5))


# ==========================================
# PART 4: PYTHON CLOSURES
# ==========================================

# A closure is a nested function that remembers
# variables from its outer function.
#
# The inner function can still use the outer
# function's variable even after the outer
# function has finished running.


# ------------------------------------------
# Adding numbers with a closure
# ------------------------------------------

def add_number():
    num = 10

    def sum_numbers(value):
        return value + num

    return sum_numbers


result = add_number()

print("Closure result:", result(5))
print("Closure result:", result(13))


# ------------------------------------------
# Greeting with a closure
# ------------------------------------------

def greet():
    message = "Hello!"

    def name():
        print(message)

    return name


result = greet()

result()


# ------------------------------------------
# Checking whether a function is a closure
# ------------------------------------------

def outer():
    n = 12

    def inner():
        return n

    return inner


result = outer()

print("Closure value:", result.__closure__[0].cell_contents)


# ==========================================
# PART 5: NONLOCAL IN CLOSURES
# ==========================================

# The nonlocal keyword allows an inner function
# to change a variable belonging to its outer
# function.


def counter():
    count = 0

    def increase():
        nonlocal count
        count += 1
        return count

    return increase


c = counter()

print(c())
print(c())
print(c())


# ==========================================
# PART 6: DECORATORS
# ==========================================

# A decorator is a function that modifies or
# enhances another function without changing
# the original function's code.


# ------------------------------------------
# Uppercase decorator
# ------------------------------------------

def uppercase_decorator(function):

    def wrapper():
        result = function()
        return result.upper()

    return wrapper


@uppercase_decorator
def greeting():
    return "Welcome to Python"


print(greeting())


# ==========================================
# PART 7: MULTIPLE DECORATORS
# ==========================================

def uppercase_decorator(function):

    def wrapper():
        result = function()
        return result.upper()

    return wrapper


def split_string_decorator(function):

    def wrapper():
        result = function()
        return result.split()

    return wrapper


@split_string_decorator
@uppercase_decorator
def greeting():
    return "I am learning Python."


print(greeting())


# Decorators are applied from the bottom upward.
#
# First:
# uppercase_decorator
#
# Then:
# split_string_decorator


# ==========================================
# PART 8: DECORATOR WITH PARAMETERS
# ==========================================

def decorator_with_parameters(function):

    def wrapper(first_name, last_name, country):

        function(first_name, last_name, country)

        print("I live in {}".format(country))

    return wrapper


@decorator_with_parameters
def print_full_name(first_name, last_name, country):

    print(
        "I am {} {}. I love to study.".format(
            first_name,
            last_name
        )
    )


print_full_name("Izza", "Iftikhar", "Faisalabad")


# ==========================================
# PART 9: MAP FUNCTION
# ==========================================

# map() applies a function to every item
# in an iterable.
#
# Basic structure:
#
# map(function, iterable)
#
# map() returns a map object, so we commonly
# convert it to a list.


# ------------------------------------------
# map() with a normal function
# ------------------------------------------

numbers = [2, 3, 4, 5, 6]


def square(x):
    return x ** 2


numbers_squared = map(square, numbers)

print("Squared numbers:", list(numbers_squared))


# ------------------------------------------
# map() with lambda
# ------------------------------------------

numbers = [2, 3, 4, 5, 6]

square = list(map(lambda x: x ** 2, numbers))

print("Squared numbers:", square)


# ------------------------------------------
# Convert names to uppercase
# ------------------------------------------

names = ["Amna", "Ali", "Akbar"]

names_upper_case = map(
    lambda name: name.upper(),
    names
)

print("Uppercase names:", list(names_upper_case))


# ==========================================
# PART 10: FILTER FUNCTION
# ==========================================

# filter() keeps only the items that satisfy
# a condition.
#
# Basic structure:
#
# filter(function, iterable)


# ------------------------------------------
# filter() with a normal function
# ------------------------------------------

numbers = [12, 23, 46, 14, 68, 45]


def even(num):
    return num % 2 == 0


even_numbers = list(filter(even, numbers))

print("Even numbers:", even_numbers)


# ------------------------------------------
# Filter long strings
# ------------------------------------------

subjects = [
    "mathematics",
    "trigonometry",
    "chemistry",
    "physics"
]

filter_subjects = list(
    filter(
        lambda subject: len(subject) > 8,
        subjects
    )
)

print("Long subjects:", filter_subjects)


# ------------------------------------------
# Filter even numbers with lambda
# ------------------------------------------

numbers = [2, 3, 4, 5, 6, 7, 8]

even_numbers = list(
    filter(
        lambda x: x % 2 == 0,
        numbers
    )
)

print("Even numbers:", even_numbers)


# ------------------------------------------
# Filter odd numbers with lambda
# ------------------------------------------

numbers = [5, 6, 7, 8, 9]

odd_numbers = list(
    filter(
        lambda x: x % 2 == 1,
        numbers
    )
)

print("Odd numbers:", odd_numbers)


# ==========================================
# PART 11: REDUCE FUNCTION
# ==========================================

# reduce() repeatedly applies a function to
# the items and reduces them to one final value.
#
# reduce() comes from the functools module.


from functools import reduce


numbers_str = ["1", "2", "3", "4"]


def add_two_nums(x, y):
    return int(x) + int(y)


total = reduce(add_two_nums, numbers_str)

print("Total:", total)


# ------------------------------------------
# reduce() with numbers
# ------------------------------------------

numbers = [1, 2, 3, 4, 5]


def multiply(x, y):
    return x * y


product_result = reduce(multiply, numbers)

print("Product:", product_result)


# ==========================================
# PART 12: SORT FUNCTION
# ==========================================

# sort() changes the original list.
#
# Without a key:
# Python sorts strings alphabetically.


subjects = [
    "math",
    "english",
    "urdu",
    "geography",
    "calculus"
]

subjects.sort()

print("Sorted subjects:", subjects)


# ------------------------------------------
# sort() using a function
# ------------------------------------------

subjects = [
    "math",
    "english",
    "urdu",
    "geography",
    "calculus"
]

subjects.sort(key=len)

print("Sorted by length:", subjects)


# ==========================================
# PART 13: EXERCISE DATA
# ==========================================

countries = [
    "Estonia",
    "Finland",
    "Sweden",
    "Denmark",
    "Norway",
    "Iceland"
]

names = [
    "Asabeneh",
    "Lidiya",
    "Ermias",
    "Abraham"
]

numbers = [
    1, 2, 3, 4, 5,
    6, 7, 8, 9, 10
]


# ==========================================
# PART 14: BASIC FOR LOOP PRACTICE
# ==========================================

# Print each country

for country in countries:
    print(country)


# Print each name

for name in names:
    print(name)


# Print each number

for number in numbers:
    print(number)


# ==========================================
# PART 15: MAP EXERCISES
# ==========================================

# ------------------------------------------
# Convert countries to uppercase
# ------------------------------------------

countries = [
    "Estonia",
    "Finland",
    "Sweden",
    "Denmark",
    "Norway",
    "Iceland"
]


def uppercase(country):
    return country.upper()


uppercase_countries = map(uppercase, countries)

print(
    "Uppercase countries:",
    list(uppercase_countries)
)


# ------------------------------------------
# Square every number
# ------------------------------------------

numbers = [
    1, 2, 3, 4, 5,
    6, 7, 8, 9, 10
]


def square(num):
    return num ** 2


squared_numbers = map(square, numbers)

print(
    "Squared numbers:",
    list(squared_numbers)
)


# ------------------------------------------
# Convert names to uppercase
# ------------------------------------------

names = [
    "Asabeneh",
    "Lidiya",
    "Ermias",
    "Abraham"
]


def uppercase(name):
    return name.upper()


uppercase_names = map(uppercase, names)

print(
    "Uppercase names:",
    list(uppercase_names)
)


# ==========================================
# PART 16: FILTER EXERCISES
# ==========================================

# ------------------------------------------
# Countries containing "land"
# ------------------------------------------

countries = [
    "Estonia",
    "Finland",
    "Sweden",
    "Denmark",
    "Norway",
    "Iceland"
]


def contain_land(country):
    return "land" in country


filter_land = filter(contain_land, countries)

print(
    "Countries containing land:",
    list(filter_land)
)


# ------------------------------------------
# Countries with exactly six characters
# ------------------------------------------

def exactly_six(country):
    return len(country) == 6


filter_country = filter(
    exactly_six,
    countries
)

print(
    "Countries with six characters:",
    list(filter_country)
)


# ------------------------------------------
# Countries with six or more characters
# ------------------------------------------

def six_or_more(country):
    return len(country) >= 6


filter_countries = filter(
    six_or_more,
    countries
)

print(
    "Countries with six or more characters:",
    list(filter_countries)
)


# ------------------------------------------
# Countries starting with E
# ------------------------------------------

def starts_with_e(country):
    return country.startswith("E")


result = filter(
    starts_with_e,
    countries
)

print(
    "Countries starting with E:",
    list(result)
)


# ==========================================
# PART 17: DIFFERENCE BETWEEN MAP,
# FILTER AND REDUCE
# ==========================================

# map()
# Applies a function to every item.
#
# Example:
# [1, 2, 3]
# becomes
# [2, 4, 6]
# when multiplied by 2.


# filter()
# Keeps only items that satisfy a condition.
#
# Example:
# [1, 2, 3, 4]
# becomes
# [2, 4]
# when filtering even numbers.


# reduce()
# Combines items into one final result.
#
# Example:
# [1, 2, 3, 4]
# becomes
# 10


# ==========================================
# PART 18: HIGHER-ORDER FUNCTION,
# CLOSURE AND DECORATOR
# ==========================================

# Higher-order function:
# A function that takes another function
# as an argument or returns a function.


# Closure:
# A nested function that remembers variables
# from its outer function.


# Decorator:
# A function that modifies or enhances
# another function without changing its
# original code.


# ==========================================
# PART 19: EXTRA BEGINNER PRACTICE
# ==========================================


# ------------------------------------------
# Extra 1: Double every number using map
# ------------------------------------------

numbers = [1, 2, 3, 4, 5]

doubled = list(
    map(lambda x: x * 2, numbers)
)

print("Doubled:", doubled)


# ------------------------------------------
# Extra 2: Keep numbers greater than 5
# ------------------------------------------

numbers = [2, 4, 6, 7, 9, 10]

greater_than_five = list(
    filter(lambda x: x > 5, numbers)
)

print(
    "Greater than 5:",
    greater_than_five
)


# ------------------------------------------
# Extra 3: Add all numbers using reduce
# ------------------------------------------

numbers = [1, 2, 3, 4, 5]

total = reduce(
    lambda x, y: x + y,
    numbers
)

print("Total:", total)


# ------------------------------------------
# Extra 4: Sort words by length
# ------------------------------------------

words = [
    "Python",
    "SQL",
    "Flask",
    "Backend",
    "API"
]

words.sort(key=len)

print("Words sorted by length:", words)


# ------------------------------------------
# Extra 5: Create a simple closure
# ------------------------------------------

def multiplier(number):

    def multiply(value):
        return number * value

    return multiply


double = multiplier(2)
triple = multiplier(3)

print("Double:", double(5))
print("Triple:", triple(5))


# ==========================================
# DAY 15 COMPLETE
# ==========================================