class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        is_col = False
        
        # Step 1: Mark the first row and column as flags
        for i in range(m):
            if matrix[i][0] == 0:
                is_col = True
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
                    
        # Step 2: Update the inner matrix based on markers
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
                    
        # Step 3: Handle the first row
        if matrix[0][0] == 0:
            for j in range(n):
                matrix[0][j] = 0
                
        # Step 4: Handle the first column
        if is_col:
            for i in range(m):
                matrix[i][0] = 0