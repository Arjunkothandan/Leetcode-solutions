"""
class Solution:
    def romanToInt(self, s: str) -> int:
        value = {"I" : 1,"V":5,"X" : 10, "L":50 , "C":100 , "D": 500, "M":1000}
        s = s.replace("IV", "IIII").replace("IX","VIIII")
        s = s.replace("XL","XXXX").replace("XC","LXXXX")
        s = s.replace("CD","CCCC").replace("CM","DCCCC")

        return sum(map(lambda x: value[x], s))
"""
class Solution:
    def romanToInt(self, s: str) -> int:
        res = 0
        roman = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        for a, b in zip(s, s[1:]):
            if roman[a] < roman[b]:
                res -= roman[a]
            else:
                res += roman[a]

        return res + roman[s[-1]] 