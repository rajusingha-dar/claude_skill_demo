# main.py
# Entry point for the demo app.
# Demonstrates using calculator.py and utils.py together.
# Intentionally missing: argument parsing, logging, proper error handling.

from calculator import (
    add, sub, mul, div,
    average, percentage,
    factorial, fibonacci,
    celsius_to_fahrenheit,
    is_even, power
)
from utils import (
    clean_string, truncate,
    count_words, is_palindrome,
    repeat_string, format_name
)


def run_calculator_demo():
    print("=== Calculator Demo ===")
    print("add(10, 5)        :", add(10, 5))
    print("sub(10, 5)        :", sub(10, 5))
    print("mul(10, 5)        :", mul(10, 5))
    print("div(10, 5)        :", div(10, 5))
    print("power(2, 8)       :", power(2, 8))
    print("average([1..5])   :", average([1, 2, 3, 4, 5]))
    print("percentage(25,200):", percentage(25, 200))
    print("is_even(42)       :", is_even(42))
    print("factorial(6)      :", factorial(6))
    print("celsius_to_f(100) :", celsius_to_fahrenheit(100))  # BUG: will print 212 wrong
    print("fibonacci(8)      :", fibonacci(8))
    print()


def run_utils_demo():
    print("=== Utils Demo ===")
    print("clean_string  :", clean_string("  Hello   World  "))
    print("truncate      :", truncate("This is a very long sentence indeed", 20))
    print("repeat_string :", repeat_string("ha", 3))
    print("count_words   :", count_words("the quick brown fox"))
    print("is_palindrome :", is_palindrome("Racecar"))
    print("format_name   :", format_name("Raju", "Sharma"))
    print()


def run_edge_case_demo():
    print("=== Edge Case Demo (these will CRASH - bugs in the code) ===")

    # Uncomment one at a time to see each bug:

    # BUG 1: Division by zero
    # print(div(10, 0))

    # BUG 2: Average of empty list
    # print(average([]))

    # BUG 3: Percentage with zero denominator
    # print(percentage(10, 0))

    # BUG 4: Factorial of negative number (infinite recursion)
    # print(factorial(-1))

    # BUG 5: File read without existence check
    # from utils import readfile
    # print(readfile("nonexistent_file.txt"))

    print("(All edge case lines are commented out — uncomment to test bugs)")
    print()


if __name__ == "__main__":
    run_calculator_demo()
    run_utils_demo()
    run_edge_case_demo()
