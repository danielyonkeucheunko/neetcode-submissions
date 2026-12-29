class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for elem in operations:
            if elem == "+":
                a, b = stack.pop(), stack.pop()
                stack.extend([b, a, a+b])
            elif elem == "D":
                a = stack.pop()
                stack.extend([a, 2*a])
            elif elem == "C":
                stack.pop()
            else:
                stack.append(int(elem))

        return sum(stack)