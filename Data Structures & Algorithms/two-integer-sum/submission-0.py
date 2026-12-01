class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numbersMap = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in numbersMap:
                return [numbersMap[diff], i]
            numbersMap[n] = i