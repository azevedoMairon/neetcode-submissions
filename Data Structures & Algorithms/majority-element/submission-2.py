class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = dict()
        res = maxCount = 0

        for num in nums:
            if num not in count:
                count[num] = 1
            else:
                count[num] += 1

            if maxCount < count[num]:
                res = num
                maxCount = count[num]
        return res
