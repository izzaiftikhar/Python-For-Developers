# ============================================================
# DAY 13 - FUNCTIONS
# ============================================================
# A function is a reusable block of code that performs a task.
#
# We create a function using the def keyword.
#
# Today I am learning:
# - Creating functions
# - Calling functions
# - Parameters and arguments
# - return
# - Different return types
# - Default parameters
# - Keyword arguments
# - *args
# - **kwargs
# - Passing a function to another function
# ============================================================


# ============================================================
# PART 1 - CREATING AND CALLING A FUNCTION
# ============================================================

# A function is declared using def.

def generate_full_name():
    first_name = "Ayesha"
    last_name = "Ali"
    space = " "

    full_name = first_name + space + last_name

    print("Full name:", full_name)


# Calling the function
generate_full_name()


# ============================================================
# FUNCTION FOR ADDITION
# ============================================================

def adding_numbers():
    num_one = 5
    num_two = 4

    total = num_one + num_two

    print("Total:", total)


adding_numbers()


# ============================================================
# PART 2 - RETURNING A VALUE
# ============================================================

# return sends a value back from the function.

def adding_two_numbers():
    num_one = 6
    num_two = 35

    total = num_one + num_two

    return total


print("Total:", adding_two_numbers())


# ============================================================
# PART 3 - FUNCTION WITH ONE PARAMETER
# ============================================================

# A parameter is a variable inside the function definition.
# An argument is the actual value passed when calling the function.

def greetings(name):
    message = name + ", Welcome to learning Python"

    return message


print("Greetings:", greetings("Izza Iftikhar"))


# -------------------------
# Adding a number
# -------------------------

def add_numbers(number):
    num = 50

    total = number + num

    return total


print("Total:", add_numbers(50))


# -------------------------
# Square of a number
# -------------------------

def square(x):
    result = x * x

    return result


print("Square:", square(4))


# -------------------------
# Area of a circle
# -------------------------

def area_of_circle(radius):
    pi = 3.14

    area = pi * radius * radius

    return area


print("Area of circle:", area_of_circle(5))


# ============================================================
# PART 4 - FUNCTION WITH TWO PARAMETERS
# ============================================================

def generate_full_name(first_name, last_name):
    space = " "

    full_name = first_name + space + last_name

    return full_name


print(
    "Full name:",
    generate_full_name("Izza", "Iftikhar")
)


# -------------------------
# Age calculator
# -------------------------

def calculate_age(birth_year, current_year):
    age = current_year - birth_year

    return age


print("Age:", calculate_age(2007, 2026))


# ============================================================
# KEYWORD ARGUMENTS
# ============================================================

def subject_name(sub_one, sub_two):
    space = " "

    subjects = sub_one + space + sub_two

    return subjects


# Keyword arguments allow us to specify
# which parameter each value belongs to.

print(
    "Subjects:",
    subject_name(sub_one="English", sub_two="Math")
)


# ============================================================
# DIFFERENT RETURN TYPES
# ============================================================

# -------------------------
# Returning a string
# -------------------------

def name(first_name):
    return first_name


print("Name:", name("Izza Iftikhar"))


# -------------------------
# Returning a number
# -------------------------

def numbers(num_one, num_two):
    total = num_one + num_two

    return total


print("Sum of numbers:", numbers(18, 20))


# -------------------------
# Returning a boolean
# -------------------------

def is_even(n):

    if n % 2 == 0:
        return True

    return False


print("Is 5 even?", is_even(5))
print("Is 8 even?", is_even(8))


# -------------------------
# Returning a list
# -------------------------

def take_fruits():

    fruits = ["Apple", "Mango", "Banana"]

    return fruits


print("Fruits:", take_fruits())


# ============================================================
# PART 5 - DEFAULT PARAMETERS
# ============================================================

# A default parameter already has a value.
# If we don't provide an argument, Python uses the default.

def greetings(name="Ali"):

    message = name + ", Welcome to functions in Python."

    return message


print("Greetings:", greetings())
print("Greetings:", greetings("Izza"))


# -------------------------
# Default first and last name
# -------------------------

def generate_full_name(
    first_name="Ayesha",
    last_name="Ali"
):

    space = " "

    full_name = first_name + space + last_name

    return full_name


print("Full name:", generate_full_name())
print("Full name:", generate_full_name("Ali", "Akbar"))


# ============================================================
# PART 6 - ARBITRARY NUMBER OF ARGUMENTS
# ============================================================

# *args allows a function to receive any number of
# positional arguments.
#
# Inside the function, args behaves like a tuple.

def sum_of_numbers(*numbers):

    total = 0

    for num in numbers:
        total += num

    return total


print("Sum:", sum_of_numbers(4, 7, 13))
print("Sum:", sum_of_numbers(2, 5, 8, 10))


# ============================================================
# *args WITH OTHER PARAMETERS
# ============================================================

def generate_groups(team, *members):

    print("Team:", team)

    for member in members:
        print("Member:", member)


generate_groups(
    "Team-1",
    "Ali",
    "Akbar",
    "Ayesha"
)


# ============================================================
# PART 7 - FUNCTION AS A PARAMETER
# ============================================================

# In Python, a function can be passed to another function.

def square_number(n):
    return n * n


def do_something(function, x):
    return function(x)


print("Result:", do_something(square_number, 5))


# ============================================================
# FUNCTION EXERCISES - LEVEL 1
# ============================================================


# ------------------------------------------------------------
# Exercise 1
# Add two numbers.
# ------------------------------------------------------------

def add_two_numbers(num_one, num_two):

    total = num_one + num_two

    return total


print("Addition:", add_two_numbers(4, 5))


# ------------------------------------------------------------
# Exercise 2
# Calculate area of a circle.
# ------------------------------------------------------------

def area_of_circle(r):

    pi = 3.14

    area = pi * r * r

    return area


print("Circle area:", area_of_circle(13))


# ------------------------------------------------------------
# Exercise 3
# Add an arbitrary number of numbers.
# ------------------------------------------------------------

def add_all_nums(*numbers):

    total = 0

    for num in numbers:

        # Make sure each value is a number.
        if not isinstance(num, (int, float)):
            return "Please provide numbers only."

        total += num

    return total


print("Total:", add_all_nums(2, 3, 4, 5))
print("Total:", add_all_nums(2, 3, "4"))


# ------------------------------------------------------------
# Exercise 4
# Check the season based on the month.
# ------------------------------------------------------------

def check_season(month):

    month = month.strip().capitalize()

    if month in ["December", "January", "February"]:
        return "Winter"

    elif month in ["March", "April", "May"]:
        return "Spring"

    elif month in ["June", "July", "August"]:
        return "Summer"

    elif month in ["September", "October", "November"]:
        return "Autumn"

    else:
        return "Invalid month"


print("Season:", check_season("May"))


# ------------------------------------------------------------
# Exercise 5
# Calculate the slope of a line.
#
# Formula:
# slope = (y2 - y1) / (x2 - x1)
# ------------------------------------------------------------

def calculate_slope(x1, y1, x2, y2):

    if x2 == x1:
        return "Slope is undefined."

    slope = (y2 - y1) / (x2 - x1)

    return slope


print("Slope:", calculate_slope(4, 7, 3, 9))


# ------------------------------------------------------------
# Exercise 6
# Print every item in a list.
# ------------------------------------------------------------

def print_list(fruits):

    for fruit in fruits:
        print(fruit)


fruit_list = ["Apple", "Banana", "Mango"]

print_list(fruit_list)


# ============================================================
# PART 8 - FUNCTIONS WITH USER INPUT
# ============================================================

# ------------------------------------------------------------
# Exercise 7
# Ask the user for two numbers and return their sum.
# ------------------------------------------------------------

num_one = int(input("Enter a number: "))
num_two = int(input("Enter another number: "))


def calculate_sum(num1, num2):

    total = num1 + num2

    return total


print("Sum:", calculate_sum(num_one, num_two))


# ------------------------------------------------------------
# Exercise 8
# Multiply two numbers entered by the user.
# ------------------------------------------------------------

prod_1 = int(input("Enter a number: "))
prod_2 = int(input("Enter another number: "))


def multiply(a, b):

    product = a * b

    return product


print("Product:", multiply(prod_1, prod_2))


# ------------------------------------------------------------
# Exercise 9
# Find the smaller of two numbers.
# ------------------------------------------------------------

n_1 = int(input("Enter a number: "))
n_2 = int(input("Enter another number: "))


def find_smallest(a, b):

    if a > b:
        return b

    return a


print("Smallest number:", find_smallest(n_1, n_2))


# ------------------------------------------------------------
# Exercise 10
# Check whether a number is positive.
# ------------------------------------------------------------

num = int(input("Enter a number: "))


def is_positive(number):

    if number > 0:
        return "Positive"

    return "Not Positive"


print(is_positive(num))


# ============================================================
# PART 9 - DEFAULT PARAMETER PRACTICE
# ============================================================

# The message parameter has a default value.

def greet_user(name, message="Welcome!"):

    greetings = "Hello! " + name + " " + message

    return greetings


print(greet_user("Izza"))

print(greet_user("Ali", "Good Morning!"))


# ============================================================
# PART 10 - FUNCTIONS WITH LISTS
# ============================================================

# ------------------------------------------------------------
# Find the average of numbers in a list.
# ------------------------------------------------------------

def find_average(numbers):

    if len(numbers) == 0:
        return 0

    average = sum(numbers) / len(numbers)

    return average


numbers = [10, 20, 30, 40, 50]

print("Average:", find_average(numbers))


# ------------------------------------------------------------
# Count even numbers in a list.
# ------------------------------------------------------------

list_one = [2, 5, 8, 11, 14, 17, 20]


def count_even(numbers):

    count = 0

    for num in numbers:

        if num % 2 == 0:
            count += 1

    return count


print("Number of even values:", count_even(list_one))


# ============================================================
# SMALL EXTRA PRACTICE
# ============================================================

# Function to check if a number is odd.

def is_odd(number):

    return number % 2 != 0


print("Is 7 odd?", is_odd(7))
print("Is 10 odd?", is_odd(10))


# Function to find the largest of two numbers.

def find_largest(a, b):

    if a > b:
        return a

    return b


print("Largest:", find_largest(15, 20))


# Function to calculate the perimeter of a rectangle.

def rectangle_perimeter(length, width):

    return 2 * (length + width)


print("Rectangle perimeter:", rectangle_perimeter(10, 5))


# ==========================================
# DAY 13 COMPLETE
# ==========================================