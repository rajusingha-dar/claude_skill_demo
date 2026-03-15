# calculator.py
# Intentionally imperfect code - used to practice Claude Code skills on.
# Issues present: no error handling, bad variable names, repeated logic, no docstrings.

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    # BUG: no check for division by zero
    return a / b

def power(x, n):
    r = 1
    for i in range(n):   # BUG: does not handle negative exponents
        r = r * x
    return r

def average(lst):
    # BUG: crashes on empty list
    total = 0
    for i in lst:
        total = total + i   # could use sum()
    return total / len(lst)

def percentage(part, whole):
    # BUG: no check for whole == 0
    # also returns raw float, no rounding
    return (part / whole) * 100

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False   # simplifiable to: return n % 2 == 0

def factorial(n):
    # BUG: no check for negative numbers or non-integers
    if n == 0:
        return 1
    return n * factorial(n - 1)

def celsius_to_fahrenheit(c):
    # Wrong formula used intentionally
    # Correct: (c * 9/5) + 32
    return (c * 9 / 5) + 30   # BUG: should be +32 not +30

def fibonacci(n):
    # Works but very inefficient - no memoization
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[i-1] + seq[i-2])
    return seq
