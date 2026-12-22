from numbers import Real

Matrix = list[list[Real]]


def _shape(matrix: Matrix) -> tuple[int, int]:
    if not matrix or not matrix[0]: raise ValueError("matrix must be non-empty")
    columns = len(matrix[0])
    if any(len(row) != columns for row in matrix): raise ValueError("matrix must be rectangular")
    if any(not isinstance(value, Real) or isinstance(value, bool) for row in matrix for value in row):
        raise ValueError("matrix entries must be real numbers")
    return len(matrix), columns


def add(a: Matrix, b: Matrix) -> Matrix:
    rows_a, cols_a = _shape(a); rows_b, cols_b = _shape(b)
    if (rows_a, cols_a) != (rows_b, cols_b): raise ValueError("matrices must have equal dimensions")
    return [[a[i][j] + b[i][j] for j in range(cols_a)] for i in range(rows_a)]


def transpose(matrix: Matrix) -> Matrix:
    rows, cols = _shape(matrix)
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]


def multiply(a: Matrix, b: Matrix) -> Matrix:
    rows_a, cols_a = _shape(a); rows_b, cols_b = _shape(b)
    if cols_a != rows_b: raise ValueError("A columns must equal B rows")
    return [[sum(a[i][k] * b[k][j] for k in range(cols_a)) for j in range(cols_b)] for i in range(rows_a)]
