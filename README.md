# Python Matrix Operations

A dependency-free matrix module implementing addition, transpose, and matrix multiplication.

## Objective
Practice nested lists and validate matrix shapes before computation.

## Technologies Used
Python 3.10+ standard library.

## Requirements
Python 3.10+; matrices must be non-empty rectangular numeric sequences.

## Working Principle
Addition requires equal dimensions; multiplication requires columns in A equal rows in B. Inputs are copied into result matrices.

## Implementation
Functions are in `src/matrix_ops.py`; examples are in `examples/demo.py`.

## Execution Instructions
`python examples/demo.py`; run `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: numerical software.

## Results and Output
The demonstration multiplies explicit small matrices and prints the computed result; no external measurements are involved.

## Applications
Linear algebra fundamentals and small engineering calculations.

## Future Improvements
Add determinant, inverse, and NumPy comparison examples.
