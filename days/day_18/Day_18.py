# ============================================
# DAY 18 - REGULAR EXPRESSIONS (REGEX)
# ============================================

# Regular expressions are used to search for,
# match, replace, and extract patterns from text.

import re


# ============================================
# 1. re.match()
# ============================================

# re.match() checks whether a pattern appears
# at the beginning of a string.

txt = "I love coding. I code in Python."

match = re.match("I love", txt)

print(match)


# ============================================
# 2. re.findall()
# ============================================

# re.findall() returns all matches as a list.

find = re.findall("love", txt)

print(find)


# ============================================
# 3. re.search()
# ============================================

# re.search() searches the entire string and
# returns the first matching location.

search = re.search("Python", txt)

print(search)


# ============================================
# 4. re.sub()
# ============================================

# re.sub() replaces one pattern with another.

replace = re.sub("Python", "JavaScript", txt)

print(replace)


# ============================================
# 5. re.split()
# ============================================

# re.split() splits a string wherever the
# pattern is found.

txt = "I\nlove\ncoding\nin\nPython."

result = re.split("\n", txt)

print(result)


# ============================================
# 6. SIMPLE REGEX SYMBOLS
# ============================================

# \d
# Matches a single digit from 0 to 9.

txt = "I have 45 birds."

result = re.findall(r"\d", txt)

print(result)


# \d+
# Matches one or more digits together.

result = re.findall(r"\d+", txt)

print(result)


# ============================================
# 7. CHARACTER SET []
# ============================================

# [] lets us match one character from a set.

txt = "Mango and mango"

result = re.findall(r"[Mm]ango", txt)

print(result)


# ============================================
# 8. + ONE OR MORE
# ============================================

# + means the previous pattern must appear
# one or more times.

txt = "I have 45 birds and 3 cats."

result = re.findall(r"\d+", txt)

print(result)


# ============================================
# 9. * ZERO OR MORE
# ============================================

# * means the previous pattern can appear
# zero or more times.

txt = "aa apple aaaa"

result = re.findall(r"a*", txt)

print(result)


# ============================================
# 10. ? ZERO OR ONE
# ============================================

# ? means the previous pattern is optional.

txt = "email e-mail Email E-mail"

result = re.findall(r"[Ee]-?mail", txt)

print(result)


# ============================================
# 11. . ANY CHARACTER
# ============================================

# . matches any character except a newline.

txt = "cat cut cot"

result = re.findall(r"c.t", txt)

print(result)


# ============================================
# 12. ^ STARTS WITH
# ============================================

# ^ checks whether the text starts with a pattern.

txt = "Python is easy to learn."

result = re.findall(r"^Python", txt)

print(result)


# ============================================
# 13. $ ENDS WITH
# ============================================

# $ checks whether the text ends with a pattern.

txt = "I am learning Python"

result = re.findall(r"Python$", txt)

print(result)


# ============================================
# 14. | OR
# ============================================

# | means OR.
# It matches either one pattern or another.

txt = "I like Python and JavaScript."

result = re.findall(r"Python|JavaScript", txt)

print(result)


# ============================================
# 15. {} SPECIFIC NUMBER OF TIMES
# ============================================

# {4} means exactly 4 occurrences.

txt = "My birth year is 2005 and the current year is 2026."

result = re.findall(r"\d{4}", txt)

print(result)


# ============================================
# 16. {3,} AT LEAST 3 TIMES
# ============================================

txt = "12 123 1234 12345"

result = re.findall(r"\d{3,}", txt)

print(result)


# ============================================
# 17. {3,8} BETWEEN 3 AND 8 TIMES
# ============================================

txt = "12 123 12345678 123456789"

result = re.findall(r"\d{3,8}", txt)

print(result)


# ============================================
# 18. [^...] NOT THESE CHARACTERS
# ============================================

# ^ inside [] means NOT these characters.

txt = "Hello 123!"

result = re.findall(r"[^A-Za-z ]+", txt)

print(result)


# ============================================
# 19. NEGATIVE NUMBERS
# ============================================

# -? means the minus sign is optional.
# \d+ means one or more digits.

txt = "The points are -12, -4, -3, 0, 4 and 8."

result = re.findall(r"-?\d+", txt)

print(result)


# ============================================
# 20. CONVERT EXTRACTED NUMBERS TO INTEGERS
# ============================================

# Regex returns numbers as strings.
# We can convert them into integers using int().

numbers = [int(x) for x in result]

print(numbers)


# ============================================
# 21. FIND THE DISTANCE BETWEEN
#    THE FURTHEST POINTS
# ============================================

distance = max(numbers) - min(numbers)

print(distance)


# ============================================
# 22. VALID PYTHON VARIABLE NAME
# ============================================

# A Python variable name can contain:
# - letters
# - numbers
# - underscores
#
# But it cannot start with a number.

def is_valid_variable(name):
    pattern = r"^[A-Za-z_][A-Za-z0-9_]*$"

    return bool(re.fullmatch(pattern, name))


print(is_valid_variable("first_name"))

print(is_valid_variable("first-name"))

print(is_valid_variable("1first_name"))

print(is_valid_variable("firstname"))


# ============================================
# 23. CLEANING TEXT
# ============================================

# Remove unwanted symbols from a sentence.

sentence = """%I $am@% a %tea\\@cher%, &and& I lo%#ve %tea\\@ching%;

There $is nothing; &as& mo\\@re rewarding as educa\\@ting &and&

@emp%o\\@wering peo\\@ple. ;I found tea\\@ching m%o\\@re interesting

tha\\@n any other %jo\\@bs. %Do\\@es thi%s mo\\@tivate yo\\@u to be a tea\\@cher!?"""

cleaned_text = re.sub(r"[^A-Za-z\s]", "", sentence)

print(cleaned_text)


# ============================================
# 24. FIND ALL WORDS
# ============================================

# \b means word boundary.
# [A-Za-z]+ finds one or more letters.

words = re.findall(r"\b[A-Za-z]+\b", cleaned_text)

print(words)


# ============================================
# 25. COUNT WORD FREQUENCY
# ============================================

from collections import Counter

word_count = Counter(words)

print(word_count)


# ============================================
# 26. FIND THE 3 MOST FREQUENT WORDS
# ============================================

most_frequent = word_count.most_common(3)

print(most_frequent)


# ============================================
# 27. SIMPLE EXTRA PRACTICE
# ============================================

# Find all numbers from a sentence.

text = "I have 3 books, 12 pens and 25 notebooks."

numbers_found = re.findall(r"\d+", text)

print(numbers_found)


# Find all words starting with "P".

text = "Python is powerful and popular."

words_starting_p = re.findall(r"\b[Pp][A-Za-z]*\b", text)

print(words_starting_p)


# Find all three-letter words.

text = "I am learning new and fun coding skills."

three_letter_words = re.findall(r"\b[A-Za-z]{3}\b", text)

print(three_letter_words)


# Find all words containing numbers.

text = "Python3 Java8 HTML5 CSS"

words_with_numbers = re.findall(r"\b[A-Za-z]+\d+\b", text)

print(words_with_numbers)


# ============================================
# END OF DAY 18
# ============================================