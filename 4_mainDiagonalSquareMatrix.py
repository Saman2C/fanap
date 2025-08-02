# Calculates the sum of the main diagonal of a square matrix.
def sum_main_diagonal(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))

# Example usage:
matrix = [
    [1, 2, 3],
    [6, 5, 4],
    [9, 8, 7]
]   

result = sum_main_diagonal(matrix)
print("Sum of main diagonal:", result)
