# ==========================================
# DAY 16 - PYTHON ERRORS
# ==========================================

# Errors are problems that stop Python from
# executing code correctly.
#
# Different errors happen for different reasons.
#
# Today we will learn:
#
# 1. SyntaxError
# 2. NameError
# 3. IndexError
# 4. ModuleNotFoundError
# 5. AttributeError
# 6. KeyError
# 7. TypeError
# 8. ImportError
# 9. ValueError
# 10. ZeroDivisionError


# ==========================================
# PART 1: SYNTAXERROR
# ==========================================

# SyntaxError happens when Python code does not
# follow Python's grammar or syntax rules.
#
# These examples are intentionally incorrect.
#
# print "hello world!"
# print "Izza Iftikhar"
# print("25")
# if 7 > 8
#     print("no")
#
# In modern Python, print() needs parentheses.
#
# Correct examples:

print("Hello world!")
print("Izza Iftikhar")

if 7 > 8:
    print("No")


# ==========================================
# PART 2: NAMEERROR
# ==========================================

# NameError happens when we try to use a
# variable or name that Python does not know.


num = 10

# These would cause NameError:
#
# print(age)
# print(name)
# print(course)


# Correct example:

age = 20
name = "Izza"
course = "Python"

print(age)
print(name)
print(course)


# ==========================================
# PART 3: INDEXERROR
# ==========================================

# IndexError happens when we try to access
# an index that does not exist.
#
# Remember:
# List indexing starts from 0.


numbers = [1, 2, 3, 4, 5]

print(numbers[0])
print(numbers[4])


# The following would cause IndexError:
#
# print(numbers[5])
# print(numbers[6])


names = ["Ali", "Amna", "Alia"]

print(names[0])
print(names[2])


# These would cause IndexError:
#
# print(names[3])
# print(names[5])


# ==========================================
# PART 4: MODULENOTFOUNDERROR
# ==========================================

# ModuleNotFoundError happens when Python
# cannot find the module we are trying to import.
#
# These are examples of modules that do not
# exist with these names:
#
# import maths
# import randome
# import strings


# Correct example:

import math

print(math.sqrt(25))


# ==========================================
# PART 5: ATTRIBUTEERROR
# ==========================================

# AttributeError happens when an object or
# module does not have the attribute/method
# we are trying to use.


import math

print(math.pi)
print(math.sqrt(25))


name = "izza"

print(name.upper())


# These would cause AttributeError:
#
# print(math.PI)
# print(math.SQRT)
# print(name.upppercase())


# Python is case-sensitive.
#
# math.pi is correct.
# math.PI is different and does not exist.
#
# name.upper() is correct.
# name.upppercase() does not exist.


# ==========================================
# PART 6: KEYERROR
# ==========================================

# KeyError happens when we try to access a
# dictionary key that does not exist.


student = {
    "name": "Ali",
    "class": 5,
    "age": 10
}

print(student["name"])
print(student["class"])
print(student["age"])


# These would cause KeyError:
#
# print(student["names"])
# print(student["Age"])
# print(student["Class"])


# Remember:
# Dictionary keys are case-sensitive.


# A safer way to access a dictionary key
# is using get().

print(student.get("name"))
print(student.get("names"))


# If the key doesn't exist, get() returns None
# instead of raising a KeyError.


# ==========================================
# PART 7: TYPEERROR
# ==========================================

# TypeError happens when an operation is used
# with an inappropriate data type.


num = 20

# This would cause TypeError:
#
# print(num + "3")


# Correct ways:

print(num + 3)

print(str(num) + "3")


numbers = [1, 2, 3]

# This would cause TypeError:
#
# print(numbers + 6)


# We can add another list instead:

print(numbers + [6])


# ==========================================
# PART 8: IMPORTERROR
# ==========================================

# ImportError happens when a module exists,
# but the specific item we are trying to
# import cannot be found in that module.
#
# For example:
#
# from math import power
# from math import square
#
# These names are not available in the math
# module.


# Correct examples:

from math import sqrt, pow

print(sqrt(25))
print(pow(2, 3))


# Note:
#
# math.pow(2, 3)
# and
# pow(2, 3)
#
# both calculate a power.


# ==========================================
# PART 9: VALUEERROR
# ==========================================

# ValueError happens when the type of value
# is appropriate, but the actual value cannot
# be used for the operation.


# This would cause ValueError:
#
# number = int("13v")


# This would also cause ValueError:
#
# numbers = float("python")


# Correct examples:

number = int("13")

print(number)

decimal_number = float("13.5")

print(decimal_number)


# ==========================================
# PART 10: ZERODIVISIONERROR
# ==========================================

# ZeroDivisionError happens when we try to
# divide a number by zero.


# These would cause ZeroDivisionError:
#
# result = 23 / 0
# result = 25 // 0


# Correct examples:

result = 23 / 1
print(result)

result = 25 // 5
print(result)


# ==========================================
# PART 11: SEEING ERRORS WITH try/except
# ==========================================

# Python allows us to handle errors using:
#
# try:
#     code that might cause an error
#
# except:
#     code that runs if an error occurs


# ------------------------------------------
# Handling ValueError
# ------------------------------------------

try:
    number = int("hello")
except ValueError:
    print("The value cannot be converted to an integer.")


# ------------------------------------------
# Handling ZeroDivisionError
# ------------------------------------------

try:
    result = 10 / 0
except ZeroDivisionError:
    print("You cannot divide by zero.")


# ------------------------------------------
# Handling IndexError
# ------------------------------------------

numbers = [1, 2, 3]

try:
    print(numbers[5])
except IndexError:
    print("That list index does not exist.")


# ------------------------------------------
# Handling KeyError
# ------------------------------------------

student = {
    "name": "Ali",
    "age": 10
}

try:
    print(student["grade"])
except KeyError:
    print("That dictionary key does not exist.")


# ------------------------------------------
# Handling TypeError
# ------------------------------------------

try:
    print(10 + "5")
except TypeError:
    print("These two data types cannot be added together.")


# ==========================================
# PART 12: DIFFERENT EXCEPTIONS
# ==========================================

# We can handle different types of errors
# separately.


try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result:", result)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("You cannot enter zero.")


# ==========================================
# PART 13: FINALLY
# ==========================================

# finally runs whether an error happens or not.


try:
    number = int("10")
    print(number)

except ValueError:
    print("Invalid number.")

finally:
    print("This block always runs.")


# ==========================================
# PART 14: ELSE WITH try/except
# ==========================================

# else runs only when no error happens.


try:
    number = int("25")

except ValueError:
    print("Invalid value.")

else:
    print("Conversion was successful.")
    print(number)


# ==========================================
# PART 15: SIMPLE ERROR HANDLING PRACTICE
# ==========================================


# ------------------------------------------
# Exercise 1: Safe division
# ------------------------------------------

try:
    a = 20
    b = 5

    print("Division:", a / b)

except ZeroDivisionError:
    print("Cannot divide by zero.")


# ------------------------------------------
# Exercise 2: Safe integer conversion
# ------------------------------------------

value = "100"

try:
    number = int(value)
    print("Number:", number)

except ValueError:
    print("Invalid integer.")


# ------------------------------------------
# Exercise 3: Safe list access
# ------------------------------------------

numbers = [10, 20, 30]

try:
    print(numbers[1])

except IndexError:
    print("Index does not exist.")


# ------------------------------------------
# Exercise 4: Safe dictionary access
# ------------------------------------------

person = {
    "name": "Izza",
    "age": 20
}

try:
    print(person["name"])

except KeyError:
    print("Key does not exist.")


# ==========================================
# PART 16: QUICK ERROR REFERENCE
# ==========================================

# SyntaxError
# -> Python grammar/syntax is incorrect.
#
# NameError
# -> A variable/name does not exist.
#
# IndexError
# -> A list index does not exist.
#
# ModuleNotFoundError
# -> Python cannot find the module.
#
# AttributeError
# -> An object/module does not have the
#    requested attribute or method.
#
# KeyError
# -> A dictionary key does not exist.
#
# TypeError
# -> An operation uses an inappropriate
#    data type.
#
# ImportError
# -> The module exists, but the requested
#    item cannot be imported.
#
# ValueError
# -> The value is invalid for the operation.
#
# ZeroDivisionError
# -> A number was divided by zero.


# ==========================================
# DAY 16 COMPLETE
# ==========================================