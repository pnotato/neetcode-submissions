class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # set a variable for [0,0], where the row/col overlaps. 
        rowCell = 1

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    if i == 0:
                        rowCell = 0
                    else:
                        matrix[i][0] = 0
                    matrix[0][j] = 0

        for row in range(1, len(matrix)):
            if matrix[row][0] == 0:
                for cell in range(1, len(matrix[row])):
                    matrix[row][cell] = 0

        for col in range(1, len(matrix[0])):
            if matrix[0][col] == 0:
                for Vcell in range(1, len(matrix)):
                    matrix[Vcell][col] = 0

        if matrix[0][0] == 0:
            for i in range(len(matrix)):
                matrix[i][0] = 0
        
        if rowCell == 0:
            for i in range(len(matrix[0])):
                matrix[0][i] = 0

             
        