matrix = []

with open("input_mini.txt", "r") as file:
    for line in file:
        row = list(line.strip())
        matrix.append(row)

for i in range(len(matrix)):
    for j in range(len(matrix[0])): 
        print(matrix[i][j])
