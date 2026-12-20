class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        start_x = 0
        end_x = len(matrix[0])-1 # n

        start_y = 0
        end_y = len(matrix)-1 # m

        # find y
        while start_y <= end_y:
            mid_y = (start_y + end_y) // 2
            if matrix[mid_y][-1] < target:
                start_y = mid_y + 1
            elif matrix[mid_y][0] > target:
                end_y = mid_y - 1
            else:
                break
        
        if start_y > end_y:
            return False

        # find x
        while start_x <= end_x:
            mid_x = (start_x + end_x) // 2
            if matrix[mid_y][mid_x] == target:
                return True
            elif matrix[mid_y][mid_x] > target:
                end_x = mid_x - 1
            else:
                start_x = mid_x + 1
        return False
