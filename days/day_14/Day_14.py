# ==========================================
# DAY 14 - LIST COMPREHENSIONS & LAMBDA
# ==========================================


# ==========================================
# PART 1: LIST COMPREHENSION
# ==========================================

# A list comprehension is a short way to create a list.
#
# Basic structure:
# [expression for item in iterable]
#
# Example:
# [i for i in range(5)]
#
# This means:
# "Take each value from range(5) and put it into a list."


# ------------------------------------------
# Changing a string to a list of characters
# ------------------------------------------

language = "Python"

lst = [i for i in language]

print(lst)
print(type(lst))
print(len(lst))


# ------------------------------------------
# Simple list comprehension
# ------------------------------------------

numbers = [i for i in range(5)]

print(numbers)


# ------------------------------------------
# Generating a list of numbers
# ------------------------------------------

num = [i for i in range(11)]

print(num)


# ------------------------------------------
# Generating squares
# ------------------------------------------

square = [i * i for i in range(9)]

print(square)


# ------------------------------------------
# Generating cubes
# ------------------------------------------

cubes = [i ** 3 for i in range(6)]

print(cubes)


# ------------------------------------------
# Generating a list of tuples
# ------------------------------------------

# Each item will contain:
# (number, square)

number_tuples = [(i, i * i) for i in range(1, 8)]

print(number_tuples)


# ==========================================
# PART 2: LIST COMPREHENSION WITH CONDITIONS
# ==========================================

# We can add an if condition:
#
# [expression for item in iterable if condition]


# ------------------------------------------
# Generating even numbers
# ------------------------------------------

even_numbers = [i for i in range(10) if i % 2 == 0]

print(even_numbers)


# ------------------------------------------
# Generating odd numbers
# ------------------------------------------

odd_numbers = [i for i in range(20) if i % 2 == 1]

print(odd_numbers)


# ------------------------------------------
# Filtering numbers
# ------------------------------------------

numbers = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]

filter_number = [i for i in numbers if i % 2 == 0]

print(filter_number)


# ------------------------------------------
# Filtering positive numbers
# ------------------------------------------

positive_numbers = [i for i in numbers if i > 0]

print(positive_numbers)


# ------------------------------------------
# Filtering negative numbers
# ------------------------------------------

negative_numbers = [i for i in numbers if i < 0]

print(negative_numbers)


# ==========================================
# PART 3: FLATTENING LISTS
# ==========================================

# A nested list contains lists inside another list.
#
# Example:
# [[1, 2], [3, 4]]
#
# We can use multiple for loops inside a
# list comprehension to flatten it.


list_of_lists = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattening_lists = [
    number
    for row in list_of_lists
    for number in row
]

print(flattening_lists)


# ==========================================
# PART 4: LAMBDA FUNCTIONS
# ==========================================

# A lambda function is a small anonymous function.
#
# Basic structure:
#
# lambda arguments: expression
#
# Example:
# lambda a, b: a + b
#
# Lambda functions are usually useful when
# we need a small function for a short task.


# ------------------------------------------
# Adding two numbers
# ------------------------------------------

add_numbers = lambda a, b: a + b

print(add_numbers(1, 2))


# ------------------------------------------
# Taking square
# ------------------------------------------

square_numbers = lambda a: a * a

print(square_numbers(4))


# ------------------------------------------
# Taking cube
# ------------------------------------------

cube_numbers = lambda b: b ** 3

print(cube_numbers(5))


# ------------------------------------------
# Multiple variables
# ------------------------------------------

numbers = lambda a, b, c, d: a ** 2 + b * 4 - 2 * c / 4 * d

print(numbers(1, 2, 3, 4))


# ------------------------------------------
# Checking even numbers
# ------------------------------------------

even_numbers = lambda a: a % 2 == 0

print(even_numbers(6))
print(even_numbers(3))


# ==========================================
# PART 5: LAMBDA INSIDE ANOTHER FUNCTION
# ==========================================

# A normal function can return a lambda function.


def power_function(a):
    return lambda n: a ** n


square = power_function(3)(2)

print(square)


cube = power_function(5)(3)

print(cube)


# ------------------------------------------
# Adding two numbers using returned lambda
# ------------------------------------------

def add_function(b):
    return lambda n: b + n


add = add_function(3)(3)

print(add)


# ==========================================
# PART 6: LIST COMPREHENSION EXERCISES
# ==========================================


# ------------------------------------------
# Exercise 1
# Filter only negative numbers and zero
# ------------------------------------------

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

filter_numbers = [i for i in numbers if i <= 0]

print("Negative numbers and zero:", filter_numbers)


# ------------------------------------------
# Exercise 2
# Flatten a list of lists of lists
# ------------------------------------------

list_of_lists = [
    [[1, 2, 3]],
    [[4, 5, 6]],
    [[7, 8, 9]]
]

flattening_lists = [
    number
    for outer_list in list_of_lists
    for inner_list in outer_list
    for number in inner_list
]

print("Flattening lists:", flattening_lists)


# ------------------------------------------
# Exercise 3
# Create a list of tuples
# ------------------------------------------

# Each tuple contains:
# number
# 1
# square
# cube
# fourth power
# fifth power

num_tpl = [
    (i, 1, i, i ** 2, i ** 3, i ** 4, i ** 5)
    for i in range(0, 11)
]

for items in num_tpl:
    print("List of tuples:", items)


# ==========================================
# PART 7: LAMBDA PRACTICE
# ==========================================

# ------------------------------------------
# Calculate slope
# ------------------------------------------

# Formula:
# slope = (y2 - y1) / (x2 - x1)

calculate_slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)

print("Slope:", calculate_slope(2, 5, 4, 8))


# ------------------------------------------
# Calculate y-intercept
# ------------------------------------------

# Formula:
# y = mx + b
#
# Therefore:
# b = y - mx

y_intercept = lambda x, y, m: y - (m * x)

print("Y-intercept:", y_intercept(3, 5, 8))


# ==========================================
# PART 8: CONVERT NESTED NAMES
# ==========================================

# We have names inside several levels of lists.
# We want:
#
# ["Asabeneh Yetayeh", "David Smith", ...]

names = [
    [("Asabeneh", "Yetayeh")],
    [("David", "Smith")],
    [("Donald", "Trump")],
    [("Bill", "Gates")]
]

names_list = [
    f"{first} {last}"
    for name in names
    for first, last in name
]

print(names_list)


# ==========================================
# PART 9: EXTRA BEGINNER PRACTICE
# ==========================================


# ------------------------------------------
# Exercise 4
# Create numbers from 1 to 10
# ------------------------------------------

numbers = [i for i in range(1, 11)]

print("Numbers:", numbers)


# ------------------------------------------
# Exercise 5
# Create squares from 1 to 10
# ------------------------------------------

squares = [i ** 2 for i in range(1, 11)]

print("Squares:", squares)


# ------------------------------------------
# Exercise 6
# Get numbers greater than 5
# ------------------------------------------

numbers = [1, 3, 5, 7, 9, 2, 8, 4, 10]

greater_than_five = [i for i in numbers if i > 5]

print("Numbers greater than 5:", greater_than_five)


# ------------------------------------------
# Exercise 7
# Convert words to uppercase
# ------------------------------------------

words = ["python", "flask", "sql", "github"]

uppercase_words = [word.upper() for word in words]

print("Uppercase words:", uppercase_words)


# ------------------------------------------
# Exercise 8
# Get the length of every word
# ------------------------------------------

words = ["Python", "Flask", "Backend", "Developer"]

word_lengths = [len(word) for word in words]

print("Word lengths:", word_lengths)


# ------------------------------------------
# Exercise 9
# Lambda for multiplication
# ------------------------------------------

multiply = lambda a, b: a * b

print("Multiplication:", multiply(5, 4))


# ------------------------------------------
# Exercise 10
# Lambda for checking positive numbers
# ------------------------------------------

is_positive = lambda number: number > 0

print(is_positive(10))
print(is_positive(-3))


# ==========================================
# DAY 14 COMPLETE
# ==========================================