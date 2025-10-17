# Sudoku
Sudoku is my favourite puzzle game of all time - since I figured it out while doing crossword puzzles in my grandmother's magazines when I was 10.

This is a Python project that solves 9x9 sudoku puzzles from a text file, with step-by-step reasoning printed to the console to help users understand the solving process.

# Usage
<pre>
python sudoku_solver.py path/to/puzzle.txt -o path/to/solved_puzzle.txt
</pre>

- Input: A text file with 9 lines of 9 digits (0 represents an empty cell). Whitespace is ignored.
- Ouptut: A solved puzzle written to the specified output file, in the same format.

# Example Input
<pre>
9 6 2 0 7 8 5 0 0
1 0 5 0 0 9 3 0 0
3 0 0 0 0 0 8 2 0
0 0 1 0 0 0 0 7 0
6 0 0 0 5 0 0 0 8
0 0 0 6 0 3 9 0 5
0 1 8 0 0 5 0 0 0
0 0 6 8 3 2 7 0 1
7 5 3 1 9 0 4 8 0
</pre>

# Example Console Output
<pre>
$ python solve.py puzzle.txt -o solved.txt
Solving puzzle from puzzle.txt
Naked Single: Top right cell can only be a 4
</pre>

# Why this Project
- Sudoku is my favourite puzzle game - I really enjoy the blend of logic and pattern recognition with the really calming focus that comes with solving a sudoku puzzle.
- It's part of my Python learning process, and a project we got as part of the WTC curriculum.