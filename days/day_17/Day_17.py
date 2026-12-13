# ==========================================
# DAY 17 - EXCEPTION HANDLING & UNPACKING
# ==========================================


# ==========================================
# PART 1: TRY AND EXCEPT
# ==========================================

# try contains code that might cause an error.
#
# except runs if an error happens.


try:
    print(10 + "5")

except:
    print("Something went wrong!")


# ==========================================
# PART 2: TRY AND EXCEPT WITH USER INPUT
# ==========================================

# int() can raise a ValueError if the user
# enters something that is not a number.


try:
    name = input("Enter your name: ")
    born_year = int(input("Enter the year you were born: "))

    age = 2026 - born_year

    print(f"I am {name} and my age is {age}.")

except:
    print("Something went wrong!")


# ==========================================
# PART 3: SPECIFIC EXCEPTIONS
# ==========================================

# Instead of using a general except, we can
# catch a specific type of error.


try:
    name = input("Enter your name: ")

    born_year = int(
        input("Enter the year you were born: ")
    )

    age = 2026 - born_year

    print(f"I am {name} and my age is {age}.")

except TypeError:
    print("TypeError occurred!")

except ZeroDivisionError:
    print("ZeroDivisionError occurred!")

except ValueError:
    print("ValueError occurred!")


# In this example, entering something like
# "abc" for the year causes ValueError.


# ==========================================
# PART 4: ELSE AND FINALLY
# ==========================================

# else runs only when no error occurs.
#
# finally runs whether an error occurs or not.


try:
    name = input("Enter your name: ")

    born_year = int(
        input("Enter the year you were born: ")
    )

    age = 2026 - born_year

    print(f"I am {name} and my age is {age}.")

except TypeError:
    print("TypeError occurred!")

except ZeroDivisionError:
    print("ZeroDivisionError occurred!")

except ValueError:
    print("ValueError occurred!")

else:
    print("The try block completed successfully.")

finally:
    print("I always run.")


# ==========================================
# PART 5: STORING THE ERROR IN e
# ==========================================

# We can store the error in a variable using:
#
# except Exception as e:
#
# Then we can print the error message.


try:
    name = input("Enter your name: ")

    born_year = int(
        input("Enter the year you were born: ")
    )

    age = 2026 - born_year

    print(f"I am {name} and my age is {age}.")

except Exception as e:
    print("An error occurred:", e)


# ==========================================
# PART 6: UNPACKING ARGUMENTS
# ==========================================

# Unpacking means taking values from a collection
# and giving them to separate variables or
# function parameters.


# ------------------------------------------
# Unpacking a list into function arguments
# ------------------------------------------

def sum_of_four_numbers(a, b, c, d):
    return a + b + c + d


lst = [4, 5, 6, 7]

print(
    "Sum:",
    sum_of_four_numbers(*lst)
)


# *lst means:
#
# sum_of_four_numbers(
#     4,
#     5,
#     6,
#     7
# )


# ==========================================
# PART 7: UNPACKING WITH RANGE
# ==========================================

numbers = range(2, 7)

print(list(numbers))


args = [2, 7]

numbers = range(*args)

print(list(numbers))


# *args becomes:
#
# range(2, 7)


# ==========================================
# PART 8: UNPACKING LISTS
# ==========================================

countries = [
    "Finland",
    "America",
    "China",
    "Turkey",
    "Florida"
]

fin, am, *rest = countries

print(fin)
print(am)
print(rest)


# ------------------------------------------
# First, middle and last
# ------------------------------------------

numbers = [1, 2, 3, 4, 5, 6, 7]

first, *middle, last = numbers

print("First:", first)
print("Middle:", middle)
print("Last:", last)


# ==========================================
# PART 9: UNPACKING DICTIONARIES
# ==========================================

# ** is used to unpack dictionary values
# into keyword arguments.


def unpacking_person_info(
    name,
    country,
    city,
    age
):
    return (
        f"{name} lives in {country}, {city}. "
        f"He is {age} years old."
    )


person = {
    "name": "Ali",
    "country": "Pakistan",
    "city": "Faisalabad",
    "age": 28
}

print(
    unpacking_person_info(**person)
)


# ==========================================
# PART 10: PACKING ARGUMENTS WITH *args
# ==========================================

# *args allows a function to accept any number
# of positional arguments.


def sum_all(*args):

    total = 0

    for number in args:
        total += number

    return total


print(sum_all(1, 2, 3, 4))

print(
    sum_all(
        1, 2, 3, 4, 5, 6, 7, 8
    )
)


# ==========================================
# PART 11: PACKING KEYWORD ARGUMENTS
# ==========================================

# **kwargs allows a function to accept any
# number of keyword arguments.
#
# kwargs is stored as a dictionary.


def packing_person_info(**kwargs):

    for key in kwargs:
        print(f"{key} = {kwargs[key]}")

    return kwargs


print(
    packing_person_info(
        name="Izza Iftikhar",
        country="Pakistan",
        city="Faisalabad",
        age=19
    )
)


# ==========================================
# PART 12: SPREADING WITH *
# ==========================================

# The * operator can spread the elements
# of a list into another list.


lst_one = [1, 2, 3, 4]
lst_two = [5, 6, 7, 8]

numbers = [
    *lst_one,
    *lst_two
]

print(numbers)


# ------------------------------------------
# Spreading names
# ------------------------------------------

name_one = [
    "Ali",
    "Ayesha",
    "Amna"
]

name_two = [
    "Haider",
    "Zain"
]

names = [
    *name_one,
    *name_two
]

print(names)


# ==========================================
# PART 13: ENUMERATE
# ==========================================

# enumerate() gives us both:
#
# index
# item
#
# at the same time.


# ------------------------------------------
# Enumerate numbers
# ------------------------------------------

for index, item in enumerate([20, 40]):

    print(index, item)


# ------------------------------------------
# Enumerate fruits
# ------------------------------------------

fruits = (
    "Apple",
    "Banana",
    "Mango"
)

for index, fruit in enumerate(fruits):

    print(index, fruit)


# ------------------------------------------
# Enumerate a string
# ------------------------------------------

word = "Python"

for index, character in enumerate(word):

    print(index, character)


# ==========================================
# PART 14: ENUMERATE WITH STARTING INDEX
# ==========================================

# We can choose where the index starts.


fruits = [
    "Apple",
    "Banana",
    "Mango"
]

for index, fruit in enumerate(fruits, start=1):

    print(index, fruit)


# ==========================================
# PART 15: ZIP FUNCTION
# ==========================================

# zip() combines items from two or more
# iterables based on their positions.


fruits = [
    "banana",
    "orange",
    "mango",
    "plum"
]

vegetables = [
    "carrot",
    "cabbage",
    "tomato",
    "potato"
]

fruits_and_vegetables = []

for fruit, vegetable in zip(
    fruits,
    vegetables
):

    fruits_and_vegetables.append(
        {
            "fruit": fruit,
            "vegetable": vegetable
        }
    )


print(fruits_and_vegetables)


# ==========================================
# PART 16: ZIP SIMPLE EXAMPLE
# ==========================================

names = [
    "Ali",
    "Amna",
    "Ayesha"
]

ages = [
    20,
    19,
    22
]

for name, age in zip(names, ages):

    print(
        f"{name} is {age} years old."
    )


# ==========================================
# PART 17: ZIP INTO A LIST
# ==========================================

countries = [
    "Pakistan",
    "Turkey",
    "China"
]

capitals = [
    "Islamabad",
    "Ankara",
    "Beijing"
]

country_capitals = list(
    zip(countries, capitals)
)

print(country_capitals)


# ==========================================
# PART 18: EXTRA PRACTICE
# ==========================================


# ------------------------------------------
# Exercise 1: Safe division
# ------------------------------------------

try:

    first_number = int(
        input("Enter first number: ")
    )

    second_number = int(
        input("Enter second number: ")
    )

    result = first_number / second_number

except ValueError:

    print("Please enter numbers only.")

except ZeroDivisionError:

    print("You cannot divide by zero.")

else:

    print("Result:", result)

finally:

    print("Division program finished.")


# ------------------------------------------
# Exercise 2: Unpack student information
# ------------------------------------------

student = [
    "Izza",
    19,
    "Python"
]

student_name, student_age, student_course = student

print(student_name)
print(student_age)
print(student_course)


# ------------------------------------------
# Exercise 3: Use * to combine lists
# ------------------------------------------

python_topics = [
    "Variables",
    "Loops",
    "Functions"
]

backend_topics = [
    "Flask",
    "APIs",
    "Databases"
]

all_topics = [
    *python_topics,
    *backend_topics
]

print(all_topics)


# ------------------------------------------
# Exercise 4: Use enumerate
# ------------------------------------------

skills = [
    "Python",
    "Flask",
    "SQL",
    "Git"
]

for index, skill in enumerate(skills, start=1):

    print(
        f"{index}. {skill}"
    )


# ------------------------------------------
# Exercise 5: Use zip
# ------------------------------------------

students = [
    "Ali",
    "Amna",
    "Ayesha"
]

scores = [
    85,
    92,
    78
]

for student, score in zip(
    students,
    scores
):

    print(
        f"{student}: {score}"
    )


# ==========================================
# QUICK REFERENCE
# ==========================================

# try / except
# -> Handles errors instead of allowing the
#    program to stop unexpectedly.
#
# else
# -> Runs when no exception occurs.
#
# finally
# -> Runs whether an exception occurs or not.
#
# *args
# -> Packs multiple positional arguments.
#
# **kwargs
# -> Packs multiple keyword arguments.
#
# *list
# -> Unpacks a list/tuple.
#
# **dictionary
# -> Unpacks a dictionary into keyword arguments.
#
# enumerate()
# -> Gives index and item together.
#
# zip()
# -> Combines items from multiple iterables.


# ==========================================
# DAY 17 COMPLETE
# ==========================================