class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets = [[]]

        for n in nums:
            for subset in subsets[:]:
                newSubset = subset.copy()
                newSubset.append(n)
                subsets.append(newSubset)

        return subsets