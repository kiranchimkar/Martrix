from sympy import*

x, y, z = symbols("x y z")

A = Matrix([[2, 1, -1], [1, -2, 3], [3, -1, 2]])
B = Matrix([4, 7, 5])

aug = A.row_join(B)

print("Rank of A:", A.rank())
print("Rank of [A|B]:", aug.rank())

sol = linsolve((A, B), [x, y, z])
print("Solution:", sol)

if len(sol) == 0:
  print("No solution")
elif sol.is_FiniteSet:
  print("Unique solution")
else:
  print("Infinitely many solutions")