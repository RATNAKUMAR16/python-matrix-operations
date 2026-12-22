from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from matrix_ops import add, multiply, transpose
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
print("A+B:", add(A, B))
print("A*B:", multiply(A, B))
print("transpose(A):", transpose(A))
