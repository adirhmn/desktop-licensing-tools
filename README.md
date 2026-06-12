# Desktop Licensing - Developer Test Solutions

## Assignment 1: Word Reversal (C++)

Code: `assignment1/reverse_words.cpp`

Reverses each alphanumeric word in a string while keeping spaces and punctuation in place.
Includes the original assert test case plus a few extra ones.

How to compile and run:
```bash
g++ -std=c++17 assignment1/reverse_words.cpp -o reverse_words
./reverse_words
```

---

## Assignment 2: Version Updater (Python)

Code: `assignment2/update_version.py`
Test: `assignment2/test_update_version.py`

Refactored the intern's code:
- Consolidated the two update functions into one reusable `update_file()` 
- Fixed `0755` octal syntax for Python 3 compatibility
- Uses temp file + `os.replace()` instead of `os.remove()` + `os.rename()`
- Added env var checks

How to test:
```bash
python assignment2/test_update_version.py
```
