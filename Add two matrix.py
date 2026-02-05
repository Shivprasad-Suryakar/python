# Function to add two matrices
def add_matrices(mat1, mat2):

    # Check if the matrices have the same dimensions
    if len(mat1) != len(mat2) or len(mat1[0]) !=len(mat2[0]):
        return "Matrices must have the same dimensions for addition"
    
    # /Initialize an empty result matrix with the same directions
    result = []
    for i range(len(mat1)):
        for j in range(len(mat11[0])):
        row.append(mat1[i][j] + mat2[i][j])
    result.append(row)

    return result

    