class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # [index, temp]
        for i, v in enumerate(temperatures):
            while stack and v > stack[-1][1]:
                sIndex, sTemp = stack.pop()
                res[sIndex] = (i - sIndex)
            stack.append([i, v])
        return res

