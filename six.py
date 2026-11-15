def create_sparse_matrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    
    # List to store the 3-tuple representation
    # Header row: [total_rows, total_cols, non_zero_count]
    sparse_representation = [[rows, cols, 0]]
    
    non_zero_count = 0
    
    # Traverse the 2D matrix to find non-zero elements
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] != 0:
                non_zero_count += 1
                sparse_representation.append([i, j, matrix[i][j]])
                
    # Update the non-zero count in the header row
    sparse_representation[0][2] = non_zero_count
    return sparse_representation

def display_sparse(sparse_mat):
    print("Row\tCol\tValue")
    print("-" * 22)
    for row in sparse_mat:
        print(f"{row[0]}\t{row[1]}\t{row[2]}")



# Example 4x5 sparse matrix 
row1 = [0, 0, 3, 0, 4]
row2 = [0, 0, 5, 7, 0]
row3 = [0, 0, 0, 0, 0]
row4 = [0, 2, 6, 0, 0]

normal_matrix = [row1, row2, row3, row4]


print("Original 2D Matrix:")
for r in normal_matrix:
    print(r)

print("\nSparse Matrix Representation (3-Tuple Array):")
sparse = create_sparse_matrix(normal_matrix)
display_sparse(sparse)
