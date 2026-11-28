class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ["+", "-", "*", "/"]:
                stack.append(token)
            else:
                first = stack.pop()
                second = stack.pop()
                match token:
                    case "+":
                        stack.append(int(second) + int(first))
                    case "-":
                        stack.append(int(second) - int(first))
                    case "*":
                        stack.append(int(second) * int(first))
                    case "/":
                        stack.append(int(int(second) / int(first)))
        return int(stack[0])
