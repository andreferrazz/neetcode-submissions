class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def matrixBinarySearch(matrix, l, r):
            if l > r:
                return False
            
            mid = (l + r) // 2
            row = matrix[mid]

            if row[0] <= target <= row[-1]:
                return binarySearch(row, 0, len(row) - 1)
            elif target < row[0]:
                return matrixBinarySearch(matrix, l, mid - 1)
            else:
                return matrixBinarySearch(matrix, mid + 1, r)

        def binarySearch(nums, l, r):
            print(nums)
            if l > r:
                return False
            
            mid = (l + r) // 2
            num = nums[mid]

            if num == target:
                return True
            elif target < num:
                return binarySearch(nums, l, mid - 1)
            else:
                return binarySearch(nums, mid + 1, r)

        return matrixBinarySearch(matrix, 0, len(matrix) - 1)