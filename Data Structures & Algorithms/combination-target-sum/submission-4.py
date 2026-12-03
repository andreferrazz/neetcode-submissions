class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []

        def dfs(i, combination, combinationSum):
            n = nums[i]
            
            if combinationSum + n == target and i < len(nums) - 1:
                combinations.append(combination + [n])
                dfs(i + 1, combination, combinationSum)
            
            if combinationSum + n == target and i >= len(nums) - 1:
                combinations.append(combination + [n])
            
            elif combinationSum + n < target and i < len(nums) - 1:
                dfs(i, combination + [n], combinationSum + n)
                dfs(i + 1, combination, combinationSum)
            
            elif combinationSum + n < target and i >= len(nums) - 1:
                dfs(i, combination + [n], combinationSum + n)
            
            elif combinationSum + n > target and i < len(nums) - 1:
                dfs(i + 1, combination, combinationSum)

        dfs(0, [], 0)
        return combinations