# Center-Out Spiral Number Generator and Path finder

A Python project that generates a two-dimensional matrix filled with consecutive numbers in a spiral pattern, starting from the center and expanding outward.

The spiral starts with `1` at the center and follows a counterclockwise direction:

**Right → Up → Left → Down**

The project also identifies the position of a given number and calculates a route from that position toward the center of the matrix.

## Features

- Generates a square matrix containing a spiral sequence of numbers.
- Starts numbering from the center of the matrix.
- Expands outward in a counterclockwise spiral.
- Automatically determines the matrix size based on the input number.
- Finds the coordinates of the requested number.
- Calculates a route from the requested number toward the center.
- Displays the generated matrix, initial position, and route.
- Measures and displays execution time.

## How the Spiral Works

The spiral starts at the center with the number `1`.

The numbers are placed according to the following movement pattern:

1. Move right by 1 step.
2. Move up by 1 step.
3. Move left by 2 steps.
4. Move down by 2 steps.
5. Move right by 3 steps.
6. Move up by 3 steps.
7. Continue increasing the step length after every two directions.

### Example

For a matrix containing the first 25 numbers, the generated spiral looks like this:

```text
21  22  23  24  25
20   7   8   9  10
19   6   1   2  11
18   5   4   3  12
17  16  15  14  13
```


## Requirements

- Python 3.9 or newer (the project uses built-in generic type annotations).
- No external libraries are required.

## Installation and Usage

1. Clone or download the repository.
2. Open a terminal in the project directory.
3. Run the program:

```bash
python main.py
```
You can also use the executable located in /dist/Block-path-finder.exe
4. Enter a positive integer when prompted.

The program generates the corresponding spiral matrix and displays the route associated with the entered number.

To terminate the program, enter:

```text
exit
```

## Functions

### 1. `num_block(n)`

Generates the spiral matrix needed to represent the requested number.

**Parameter:**
- `n`: The target number.

**Process:**
- Determines the smallest odd-sized square that can contain `n`.
- Creates an empty square matrix.
- Places `1` at the center.
- Fills the matrix using the right-up-left-down movement pattern.
- Tracks the coordinates of the target number.

**Returns:**

```python
[block, w, loc]
```

Where:
- `block`: The generated spiral matrix.
- `w`: The width and height of the matrix.
- `loc`: The coordinates `(row, column)` of the target number.

### 2. `give_path(n)`

Generates the matrix and calculates a route from the target number toward the center.

**Parameter:**
- `n`: The target number.

**Process:**
- Calls `num_block(n)` to generate the matrix.
- Determines the relative position of the target number compared to the center.
- Builds a route by moving along the row or column toward the center.
- Converts the route into a readable string.

**Returns:**

```python
[block, loc, r_path, r]
```

Where:
- `block`: The generated matrix.
- `loc`: The coordinates of the target number.
- `r_path`: A list containing the numbers along the route.
- `r`: A string representation of the route.

## Example Output

The program displays:

- The generated spiral matrix.
- The initial coordinates of the requested number.
- The route taken toward the center.
- The execution time.

## Implementation Details

### Matrix Dimensions

The program uses an odd-sized square matrix so that there is always exactly one central cell.

The matrix width is determined by finding the smallest odd integer `w` satisfying:

```python
n <= w**2
```

### Spiral Directions

The movement directions are represented using row and column offsets:

```python
dirs = [
    (0, 1),   # Right
    (-1, 0),  # Up
    (0, -1),  # Left
    (1, 0)    # Down
]
```

The direction index is updated cyclically, and the number of steps increases after every two directions.

### Route Calculation

The route is constructed by checking which quadrant contains the target number relative to the center.

The program then moves toward the center along the appropriate vertical and horizontal directions.

## Notes and Limitations

- The program is designed for positive integer inputs.
- The matrix dimensions are always odd.
- The current implementation searches for matrix widths only up to `317`.
- The input loop accepts `exit` as its termination command.
- The route is represented as a sequence of numbers rather than coordinates.

## Technologies Used

- Python
- Built-in `time` module
- Two-dimensional lists
- Loops and conditional statements
- Coordinate-based matrix traversal

## License

This project is available for educational and personal use.
