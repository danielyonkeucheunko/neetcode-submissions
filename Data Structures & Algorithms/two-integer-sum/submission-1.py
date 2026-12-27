class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {}

        for index, elem in enumerate(nums):
            hmap[elem] = index

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hmap and hmap[diff] != i:
                return [i , hmap[diff]]
        return False

