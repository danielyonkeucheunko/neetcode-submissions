class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup = set()
        for elem in nums:
            if elem in dup:
                return True
            dup.add(elem)
        return False