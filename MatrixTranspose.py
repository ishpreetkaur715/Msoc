# Input rows and columns
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []

print("Enter matrix elements:")

# Taking matrix input
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print("Original Matrix:")
for row in matrix:
    print(row)

# Transpose
print("Transpose Matrix:")

for i in range(cols):
    for j in range(rows):
        print(matrix[j][i], end=" ")
    print()