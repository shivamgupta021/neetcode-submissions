class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n, m = len(matrix), len(matrix[0])
        low, high = 0, (n * m) - 1

        while low <= high:
            mid = (low + high) // 2
            num = matrix[mid // m][mid % m]
            if num == target:
                return True
            elif num > target:
                high = mid - 1
            else:
                low = mid + 1

        return False