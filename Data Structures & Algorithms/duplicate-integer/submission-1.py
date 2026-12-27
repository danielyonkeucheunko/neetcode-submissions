class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hmap = Counter(nums)

        for k, v in hmap.items():
            if v >= 2:
                return True

        return False
         