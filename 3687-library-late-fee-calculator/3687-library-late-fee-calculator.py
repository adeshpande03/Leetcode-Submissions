class Solution:
    def lateFee(self, daysLate: List[int]) -> int:
        t = 0
        for i in daysLate:
            if i == 1:
                t += 1
            elif 2 <= i <= 5:
                t+=2 * i
            else:
                t += 3 * i
        return t