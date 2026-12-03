class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []

        def findCombinations(i, combination, combinationSum):
            n = nums[i]
            
            if combinationSum + n == target and i < len(nums) - 1:
                combinations.append(combination + [n])
                findCombinations(i + 1, combination, combinationSum)
            
            if combinationSum + n == target and i >= len(nums) - 1:
                combinations.append(combination + [n])
            
            elif combinationSum + n < target and i < len(nums) - 1:
                findCombinations(i, combination + [n], combinationSum + n)
                findCombinations(i + 1, combination, combinationSum)
            
            elif combinationSum + n < target and i >= len(nums) - 1:
                findCombinations(i, combination + [n], combinationSum + n)
            
            elif combinationSum + n > target and i < len(nums) - 1:
                findCombinations(i + 1, combination, combinationSum)

        findCombinations(0, [], 0)
        return combinations