class Solution:
    def search(self, nums: List[int], target: int) -> int:
         
        def binarySearch(nums, l, r):
            if l > r:
                return -1
            mid = (l + r) // 2
            print(mid)
            num = nums[mid]
            
            if num == target:
                return mid
            elif num > target:
                return binarySearch(nums, l, mid - 1)
            else:
                return binarySearch(nums, mid + 1, r)

        return binarySearch(nums, 0, len(nums) - 1)