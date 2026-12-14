class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        digit = int("".join(map(str, digits)))
        digit += 1
        digit = str(digit)
        return list(map(int, digit))
