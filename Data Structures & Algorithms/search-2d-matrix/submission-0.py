class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 2D matrix is virtually 1D sorted array
        low = 0
        high = len(matrix) * len(matrix[0]) - 1
        
        while low <= high:
            mid = low + (high - low) // 2
            # Every full row contains n elements (in m x n matrix). How many 
            #  complete rows come before 'mid'
            row = mid // len(matrix[0])
            # How many steps into the current row that 'mid' sits
            col = mid % len(matrix[0])
            if matrix[row][col] < target:
                low = mid + 1
            elif matrix[row][col] > target:
                high = mid - 1
            else:
                return True
            
        return False