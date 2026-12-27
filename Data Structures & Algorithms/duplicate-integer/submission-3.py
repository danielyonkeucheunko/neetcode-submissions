class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dups = set(nums)
        return True if len(nums) != len(dups) else False