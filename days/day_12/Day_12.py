# ============================================================
# DAY 12 - LOOPS
# ============================================================
# Today I am learning how to repeat code using loops.
#
# Main topics:
# 1. while loop
# 2. break
# 3. continue
# 4. for loop
# 5. range()
# 6. Nested loops
# 7. for...else
# 8. pass
# ============================================================


# ============================================================
# PART 1 - WHILE LOOP
# ============================================================

# A while loop keeps running as long as its condition is True.

count = 0

while count < 5:
    print(count)
    count = count + 1


# -------------------------
# While loop with else
# -------------------------

count = 0

while count < 10:
    print(count)
    count = count + 1
else:
    print("Loop finished at:", count)


# ============================================================
# PART 2 - BREAK
# ============================================================

# break immediately stops the loop.

count = 0

while count < 5:
    print(count)
    count = count + 1

    if count == 3:
        break


# ============================================================
# PART 3 - CONTINUE
# ============================================================

# continue skips the current iteration
# and moves to the next iteration.

count = 0

while count < 5:

    if count == 3:
        count = count + 1
        continue

    print(count)
    count = count + 1


# ============================================================
# PART 4 - FOR LOOP
# ============================================================

# A for loop is commonly used to go through
# each item in a collection.


# -------------------------
# For loop with a list
# -------------------------

numbers = [0, 1, 2, 3, 4, 5]

for number in numbers:
    print(number)


# -------------------------
# For loop with a tuple
# -------------------------

numbers = (0, 1, 2, 3, 4, 5)

for number in numbers:
    print(number)


# -------------------------
# For loop with a string
# -------------------------

skill = "Python"

for letter in skill:
    print(letter)


# -------------------------
# For loop with a dictionary
# -------------------------

student = {
    "name": "Ali",
    "age": 24,
    "skills": ["Python", "SQL", "CSS"],
    "graduate": True
}


# By default, looping through a dictionary gives its keys.

for key in student:
    print(key)


# Loop through dictionary values.

for value in student.values():
    print(value)


# Loop through both keys and values.

for key, value in student.items():
    print(key, value)


# -------------------------
# For loop with a set
# -------------------------

companies = {"Amazon", "Enterprises", "Apple", "IBM"}

for company in companies:
    print(company)


# ============================================================
# PART 5 - BREAK IN A FOR LOOP
# ============================================================

numerals = [0, 1, 2, 3, 4, 5, 6, 7]

for number in numerals:
    print(number)

    if number == 4:
        break


# ============================================================
# PART 6 - CONTINUE IN A FOR LOOP
# ============================================================

marks = (80, 45, 63, 98, 50)

for mark in marks:

    if mark == 63:
        continue

    print(mark)


# ============================================================
# PART 7 - RANGE()
# ============================================================

# range() creates a sequence of numbers.
#
# range(stop)
# range(start, stop)
# range(start, stop, step)
#
# The stop value is NOT included.


lst = list(range(11))

print("List:", lst)


st = set(range(5))

print("Set:", st)


tpl = tuple(range(0, 10, 2))

print("Tuple:", tpl)


lst = list(range(1, 9, 2))

print("Odd numbers:", lst)


st = set(range(3, 17, 3))

print("Multiples of 3:", st)


# ============================================================
# PART 8 - NESTED FOR LOOP
# ============================================================

# A nested loop means putting one loop inside another loop.

for i in range(3):

    print(f"Outer loop: {i}")

    for j in range(3):
        print(f"Inner loop: {j}")


# ============================================================
# MULTIPLICATION TABLE
# ============================================================

for i in range(1, 6):

    for j in range(1, 6):
        print(i * j, end=" ")

    print()


# ============================================================
# PRINTING A SQUARE
# ============================================================

for i in range(5):

    for j in range(5):
        print("*", end=" ")

    print()


# ============================================================
# RIGHT TRIANGLE PATTERN
# ============================================================

for i in range(1, 6):

    for j in range(i):
        print("*", end=" ")

    print()


# ============================================================
# COORDINATES
# ============================================================

for i in range(3):

    for j in range(3):
        print(f"({i}, {j})")


# ============================================================
# PART 9 - FOR...ELSE
# ============================================================

# The else block runs when the loop finishes normally.
# If the loop is stopped using break, the else block does not run.


# -------------------------
# Searching for a number
# -------------------------

numbers = [4, 6, 3, 8]
target = 4

for num in numbers:

    if num == target:
        print("Target found!")
        break

else:
    print("Target not found!")


# -------------------------
# Another for...else example
# -------------------------

numbers = [0, 1, 2, 3, 4]

for number in numbers:
    print(number)

else:
    print("The loop finished normally.")


# ============================================================
# PART 10 - PASS
# ============================================================

# pass means "do nothing".
# It is useful when we need a statement syntactically,
# but do not want to perform any action yet.

for i in range(5):

    if i == 2:
        pass

    print(i)


# ============================================================
# PART 11 - SIMPLE LOOP PRACTICE
# ============================================================

# Print numbers from 0 to 5.

for i in range(6):
    print(i)


# Print numbers from 1 to 5.

for i in range(1, 6):
    print(i)


# Print numbers from 5 to 1.

for i in range(5, 0, -1):
    print(i)


# ============================================================
# LOOP EXERCISES - LEVEL 1
# ============================================================


# ------------------------------------------------------------
# Exercise 1
# Iterate from 0 to 10 using a while loop.
# ------------------------------------------------------------

count = 0

while count <= 10:
    print(count)
    count = count + 1

print()


# Do the same using a for loop.

for i in range(11):
    print(i)


# ------------------------------------------------------------
# Exercise 2
# Iterate from 10 to 0 using a while loop.
# ------------------------------------------------------------

count = 10

while count >= 0:
    print(count)
    count = count - 1


# Do the same using a for loop.

for i in range(10, -1, -1):
    print(i)


# ------------------------------------------------------------
# Exercise 3
# Print a triangle using #.
# ------------------------------------------------------------

for i in range(1, 8):

    for j in range(i):
        print("#", end=" ")

    print()


# ------------------------------------------------------------
# Exercise 4
# Create 8 rows and 8 columns of #.
# ------------------------------------------------------------

for i in range(8):

    for j in range(8):
        print("#", end=" ")

    print()


# ------------------------------------------------------------
# Exercise 5
# Iterate through a list of skills.
# ------------------------------------------------------------

skills = ["Python", "Numpy", "Pandas", "Django", "Flask"]

for skill in skills:
    print(skill)


# ------------------------------------------------------------
# Exercise 6
# Print even numbers from 0 to 100.
# ------------------------------------------------------------

for i in range(0, 101, 2):
    print(i)


# ------------------------------------------------------------
# Exercise 7
# Print odd numbers from 0 to 100.
# ------------------------------------------------------------

for i in range(1, 101, 2):
    print(i)


# ------------------------------------------------------------
# Exercise 8
# Find the square of numbers from 0 to 10.
# ------------------------------------------------------------

for i in range(11):
    print(i * i)


# ------------------------------------------------------------
# Exercise 9
# Print even numbers from 50 to 100.
# ------------------------------------------------------------

for i in range(50, 101, 2):
    print(i)


# ------------------------------------------------------------
# Exercise 10
# Print even numbers from 100 down to 0.
# ------------------------------------------------------------

for i in range(100, -1, -2):
    print(i)


# ------------------------------------------------------------
# Exercise 11
# Print multiplication and square values.
# ------------------------------------------------------------

for i in range(11):
    print(i, "x", i, "=", i * i)


# ============================================================
# LOOP EXERCISES - LEVEL 2
# ============================================================


# ------------------------------------------------------------
# Exercise 12
# Find the sum of numbers from 0 to 100.
# ------------------------------------------------------------

total = 0

for i in range(101):
    total = total + i

print("The sum of all numbers is:", total)


# ------------------------------------------------------------
# Exercise 13
# Find the sum of all even numbers from 0 to 100.
# ------------------------------------------------------------

even_total = 0

for i in range(0, 101, 2):
    even_total = even_total + i

print("The sum of all even numbers is:", even_total)


# ------------------------------------------------------------
# Exercise 14
# Find the sum of all odd numbers from 0 to 100.
# ------------------------------------------------------------

odd_total = 0

for i in range(1, 101, 2):
    odd_total = odd_total + i

print("The sum of all odd numbers is:", odd_total)


# ==========================================
# DAY 12 COMPLETE
# ==========================================