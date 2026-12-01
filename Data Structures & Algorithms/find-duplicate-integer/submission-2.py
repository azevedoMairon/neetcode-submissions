class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        numbersSet = set()

        for num in nums:
            if num in numbersSet:
                return num

            numbersSet.add(num)    