# utils.py
# Intentionally imperfect helper utilities.
# Issues: inconsistent naming, magic numbers, no type hints, repeated code.

import os
import json

def readfile(path):
    # BUG: no check if file exists before opening
    f = open(path, "r")
    data = f.read()
    f.close()   # should use context manager (with open(...) as f)
    return data

def writefile(path, content):
    f = open(path, "w")
    f.write(content)
    f.close()   # should use context manager

def load_json(path):
    # BUG: no error handling for invalid JSON or missing file
    f = open(path)
    return json.load(f)
    # BUG: file handle never closed

def save_json(path, data):
    f = open(path, "w")
    json.dump(data, f)
    f.close()

def file_exists(p):
    return os.path.exists(p)

def get_extension(filename):
    # Fragile: breaks on filenames with no dot
    return filename.split(".")[-1]

def clean_string(s):
    s = s.strip()
    s = s.lower()
    s = s.replace("  ", " ")   # BUG: only removes double spaces, not triple+
    return s

def truncate(text, max):   # 'max' shadows Python builtin
    if len(text) > max:
        return text[:max] + "..."
    return text

def repeat_string(s, n):
    result = ""
    for i in range(n):        # could just use s * n
        result = result + s
    return result

def count_words(sentence):
    words = sentence.split(" ")    # BUG: does not handle multiple spaces or newlines
    return len(words)

def is_palindrome(word):
    word = word.lower()
    reversed_word = ""
    for ch in word:
        reversed_word = ch + reversed_word   # inefficient, could use word[::-1]
    if word == reversed_word:
        return True
    else:
        return False

# Magic number with no explanation
TIMEOUT = 30   # what is this for? no comment

def format_name(first, last):
    # Inconsistent: other functions use snake_case args, this uses full words
    return last + ", " + first
