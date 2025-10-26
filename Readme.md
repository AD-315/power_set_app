# Power Set Generator

**AD 315 - Discrete Mathematics Assignment**

A simple Python application that generates the power set of a given set.

## What is a Power Set?

The power set of a set S is the set of all subsets of S, including the empty set and S itself.

For example:
- If S = {1, 2}, then P(S) = {∅, {1}, {2}, {1, 2}}
- Size of power set = 2^n where n is the number of elements

## Requirements

- Python 3.x
- No external dependencies

## Files

- `power_set.py` - Main program
- `test_power_set.py` - Test cases

## How to Run

### Run the Program

```bash
python power_set.py
```

### Run Tests

```bash
python test_power_set.py
```

## Usage Example

```
============================================================
POWER SET GENERATOR
============================================================

Enter the elements of your set (separated by spaces):
Example: 1 2 3  or  a b c

Your set: 1 2 3

============================================================
POWER SET RESULT
============================================================

Original Set: {'1', '2', '3'}
Number of elements: 3
Power set size: 8 (2^3)

Power Set:
------------------------------------------------------------
 1. ∅ (empty set)
 2. {1}
 3. {2}
 4. {1, 2}
 5. {3}
 6. {1, 3}
 7. {2, 3}
 8. {1, 2, 3}
============================================================
```

## Test Cases

The program includes 3 test cases:

1. **Test Case 1**: Set {1, 2} → Power set size: 4
2. **Test Case 2**: Set {a, b, c} → Power set size: 8
3. **Test Case 3**: Empty set → Power set size: 1

All tests verify that the power set size equals 2^n.

## Assignment Requirements Met

✓ **User Input**: Program accepts set elements from user  
✓ **Generate Power Set**: Uses binary representation algorithm to generate all subsets  
✓ **Display Power Set**: Shows formatted output with all subsets  
✓ **Terminal Interface**: Simple command-line interface  

## Algorithm

The program uses a binary representation method:
- For a set with n elements, there are 2^n possible subsets
- Each number from 0 to 2^n-1 represents a subset
- Binary bits indicate which elements to include

## Example Walkthrough

For set {a, b, c}:
- 000 (0) → ∅
- 001 (1) → {a}
- 010 (2) → {b}
- 011 (3) → {a, b}
- 100 (4) → {c}
- 101 (5) → {a, c}
- 110 (6) → {b, c}
- 111 (7) → {a, b, c}


Created for Discrete Mathematics course assignment.