class Solution:
    def calculate(self, s: str) -> int:
        def apply(num1, op, num2):
            if op == '+':
                return int(num1) + int(num2)
            return int(num1) - int(num2)

        def calc(i, num1, op, num2):
            if s[i] == ')':
                if op is not None and num2 is not None:
                    ans = apply(num1, op, num2)
                else:
                    ans = int(num1)
                return ans, i + 1
            if s[i] == ' ':
                return calc(i + 1, num1, op, num2)
            if s[i] in ['+', '-']:
                if num1 is not None and op is not None and num2 is not None:
                    num1 = apply(num1, op, num2)
                    num2 = None
                elif num1 is None:
                    num1 = 0
                op = s[i]
                return calc(i + 1, num1, op, num2)
            if s[i].isdigit():
                if op is None:
                    num1 = (num1 or "") + s[i]
                else:
                    num2 = (num2 or "") + s[i]
                return calc(i + 1, num1, op, num2)
            if s[i] == '(':
                val, rest = calc(i + 1, None, None, None)
                if op is None:
                    num1 = val
                else:
                    num2 = val
                return calc(rest, num1, op, num2)
        s = s + ')'
        ans, wtv = calc(0, None, None, None)
        return ans
