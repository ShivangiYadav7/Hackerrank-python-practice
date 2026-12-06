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
```



### Alphabet Rangoli
- **Problem:** Print an alphabet rangoli of a given size `N` (`0 < N < 27`) where the center has `'a'` and the letters expand symmetrically outward with `-` padding.
- **Concepts Used:** `string.ascii_lowercase`, string slicing (`[::-1]`, `[1:]`), `"-".join()`, `.center()`, and list reversal.
- **Example Output (`size = 3`):**
```text
----c----
--c-b-c--
c-b-a-b-c
--c-b-c--
----c----

```
