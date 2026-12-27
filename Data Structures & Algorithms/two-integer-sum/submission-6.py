class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, elem in enumerate(nums):
            diff = target - elem
            if diff in seen:
                return [seen[diff], i]
            seen[elem] = i