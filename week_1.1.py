# 1. Identation
# Good
x = 10
if x > 5:
    print("Valid")
# x is defined before this line, or you get NameError.
# Bad
# if x > 5:
# print("Valid")

# 2. Line Length
# Keep lines under 79 characters
# Use line breaks for long conditions
# Good
value = 15
user_is_active = True
debug_mode = False

if (
        value > 10
        and user_is_active
        and not debug_mode
):
    print("Condition met")

# The if line is missing a colon : after the closing )

# 3. Whitespace Rules
# Around operators
# Add spaces around operators
# Good
a = 5
b = 7
x = a + b
y = b * 2
print(x, y)
print(x + y)


# After commas
# Always add space after commas
# Good
# numbers = [1, 2, 3, 4]
# Bad
# numbers = [1,2,3,4]

# 4. Naming Conventions


# Variables, functions: lowercase, words joined by _. Example: total_score, calculate_average().
# Classes: capitalize the first letter of each word, no _. Example: StudentRecord.
# Constants: all uppercase, words joined by _. Example: MAX_SIZE.

# Why calculate_average is right:
# Lowercase, correct for functions.
# Full words, clearly says what the function does.
# Good
# def calculate_average()
def calculate_average(numbers):
    return sum(numbers) / len(numbers)


scores = [8, 9, 7]
print(calculate_average(scores))

# 5. Blank Lines
# Use blank lines to separate functions
# Use 2 blank lines between top-level functions/classes

# 6. Comments
# Write meaningful comments
# Start comments with # and one space

# Calculate total marks
total = sum(scores)
print(total)


# 7. Docstrings (Required for Functions)
# Use triple quotes
# Explain purpose, not every step
def calculate_average(numbers):
    """Returns the average of a list of numbers."""
    return sum(numbers) / len(numbers)


print(calculate_average.__doc__)

# Boolean comparisons
# Bad
# if is_active == True:
# print("Active")

# Good
is_active = True

if is_active:
    print("Active")

# 89. Imports
# Place imports at the top
# One import per line
import pandas as pd
import seaborn as sns

# 10. Avoid Multiple Statements per Line
# Bad
# if x > 5: print(x)
# good
x = 9
if x > 5:
    print(x)

# 11. String Formatting
# Prefer f-strings
# Good
name = "Alex"
print(f"Hello {name}")


# Task 2: Understanding Poor Code (15 mins)

def calculate_total(a, b, c=[]):
    """Returns the total of numbers above 10, minus 1 for each number 10 or below."""
    x = 0
    for i in a:
        if (i > 10):
            x = x + i
        else:
            x = x - 1
    if b == True: print("Result is:", x)
    return x


data = [1, 5, 12, 20, 3]
result = calculate_total(data, True)
print(result)

# Q1: No. Logic blocks are hard to identify: no spacing or comments, and print/return are mixed into the loop.
# Q2: No. Names like calc, a, b, c, x, i do not describe their purpose. c is unused.
# Q3: No. Unclear purpose, mutable default c=[], redundant b==True, and both printing and returning make it hard to trace.

# Task 4: Comments and docstrings
def calculate_total(numbers, show_result):
    """Return the sum of numbers above 10, minus 1 for each number 10 or below."""
    total = 0
    for number in numbers:
        if number > 10:
            total += number
        else:
            total -= 1  # Penalty: each small value reduces the total by 1
    if show_result:
        print("Result is:", total)
    return total
#Task 5
# What is one thing you learned about code quality today?
# Clear names and comments make code easier to read, debug, and change.

# Why might poor code affect data analysis results?
# Unclear logic or hidden side effects, like a mutable default argument, can produce wrong numbers without any error message.
