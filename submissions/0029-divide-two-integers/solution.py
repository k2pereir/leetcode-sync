class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if divisor == 1:
            return dividend
        sign = (dividend > 0) == (divisor > 0)
        quotient = 0
        if dividend == -2**31 and divisor == -1:
            return (2**31) - 1
        dividend = abs(dividend)
        divisor = abs(divisor)
        if divisor == dividend:
            if sign:
                return 1
            return 0 - 1
        
        while dividend >= divisor:
            x = divisor
            multiple = 1
            while (x << 1) <= dividend:
                x = x << 1
                multiple = multiple << 1
            quotient += multiple
            dividend -= x
        
        if sign:
            return quotient
        return 0 - quotient
        
