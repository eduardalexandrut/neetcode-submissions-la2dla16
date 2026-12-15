class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        remainder = 0

        for i in range(len(digits) - 1, -1, -1):
            add_one = 1 if i == len(digits) - 1 else 0
            curr_sum = remainder + digits[i] + add_one

            if curr_sum == 10:
                remainder = 1
                digits[i] = 0
            else:
                digits[i] = curr_sum
                remainder = 0

        if remainder > 0:
            digits.insert(0, 1)

        return digits