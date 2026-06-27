# Sudoku Solver (AC-3 + Backtracking)

A command-line Sudoku solver built in Python that uses **AC-3 (Arc Consistency 3)** constraint propagation combined with **backtracking search** to solve any valid 9x9 Sudoku puzzle efficiently.

## How It Works

Instead of brute-forcing all possibilities, this solver uses two AI techniques together:

1. **AC-3 (Arc Consistency)** — Eliminates impossible values from each cell by checking constraints between neighboring cells (same row, column, or 3x3 box). This dramatically reduces the search space before backtracking even begins.

2. **Backtracking with MRV Heuristic** — When AC-3 alone can't solve the puzzle, the solver picks the cell with the fewest remaining possible values (Minimum Remaining Values) and tries each option, backtracking if a contradiction is reached.

## Features
- Solves any valid 9x9 Sudoku puzzle
- Uses constraint propagation to minimize guessing
- MRV heuristic for efficient cell selection
- Clean formatted output with grid separators
- Input validation with error handling
- Supports quit at any time

## How to Run

```bash
python sudoku.py
```

Enter the puzzle row by row. Use `0` for empty cells.

## Example

**Input:**
Row 1: 530070000

Row 2: 600195000

Row 3: 098000060

Row 4: 800060003

Row 5: 400803001

Row 6: 700020006

Row 7: 060000280

Row 8: 000419005

Row 9: 000080079


## Tech Stack
- Python 3
- collections.deque for efficient AC-3 queue management
- No external libraries required
