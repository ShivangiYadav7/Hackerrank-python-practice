# HackerRank Python Practice

Solutions and notes for Python challenges solved on HackerRank as part of ongoing coding and data science practice.

## Strings

### Designer Door Mat
- **Problem:** Create an $N \times M$ mat design ($N$ is an odd natural number, and $M = 3 \times N$) with `.|.` patterns, a centered `WELCOME` line, and `-` padding.
- **Concepts Used:** `map()`, `input().split()`, `range()` (forward and reverse with negative step), string multiplication (`*`), and `.center()`.
- **Example Input:** `9 27`
- 

- # String Formatting (Number Base Converter)

A Python solution to the **HackerRank String Formatting** challenge.

## Problem Statement
Given an integer `n`, print the following values for each integer `i` from `1` to `n`:
1. Decimal
2. Octal
3. Hexadecimal (capitalized)
4. Binary

All values are space-padded to match the width of the binary representation of `n` and are right-aligned.

## Concepts Used
- Python Built-in Functions: `oct()`, `hex()`, `bin()`
- String Slicing (`[2:]`) to remove base prefixes (`0o`, `0x`, `0b`)
- String Alignment using `.rjust(width)`

## Example Output (`n = 5`)
```text
    1     1     1     1
    2     2     2    10
    3     3     3    11
    4     4     4   100
    5     5     5   101

---

### Ek Chhoti Tip GitHub Portfolio ke liye:
Har ek HackerRank problem ke liye alag-alag repository banane ke bajaye, ek hi repository banayein (jaise **`HackerRank-Python-Solutions`**) aur uske andar saari `.py` files (jaise `string_formatting.py`, `mutations.py`, etc.) daalti jayein. Isse aapki GitHub profile zyada organized aur professional dikhegi!
