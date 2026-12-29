class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for elem in tokens:
            match elem:
                case "+":
                    second = int(stack.pop())
                    first = int(stack.pop())
                    stack.append(str(first+second))
                case "-":  
                    second = int(stack.pop())
                    first = int(stack.pop())
                    stack.append(str(first-second))
                case "*":  
                    second = int(stack.pop())
                    first = int(stack.pop())
                    stack.append(str(first*second))
                case "/":  
                    second = int(stack.pop())
                    first = int(stack.pop())
                    stack.append(str(int(first/second)))
                case _:
                    stack.append(elem)

        return int(stack.pop())