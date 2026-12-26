def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    matrix_mean = []
    n_rows = len(matrix)
    n_cols = len(matrix[0])

    if mode == 'row':
        for row in range(n_rows):
            means = 0
            for col in range(n_cols):
                means += matrix[row][col] / n_cols
            matrix_mean.append(means)
    elif mode == 'column':
        for col in range(n_cols):
            means = 0
            for row in range(n_rows):
                means += matrix[row][col] / n_rows
            matrix_mean.append(means)
    else:
        raise ValueError(f"Invalid mode: {mode}")

    return matrix_mean