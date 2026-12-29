class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for elem in tokens:
            match elem:
                case "+":
                    stack.append(stack.pop() + stack.pop())
                case "-":
                    second, first = stack.pop(), stack.pop()
                    stack.append(first - second)
                case "*":  
                    stack.append(stack.pop() * stack.pop())
                case "/":  
                    second, first = stack.pop(), stack.pop()
                    stack.append(int(first/second))
                case _:
                    stack.append(int(elem))

        return int(stack.pop())