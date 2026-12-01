class Solution:
    def quickSort(self, nums: List[int]):
        if len(nums) <= 1:
            return nums

        pivot = nums[len(nums) // 2]

        left =  []
        equal = []
        right = []

        for i, num in enumerate(nums):
            if num < pivot:
                left.append(num)
            elif num > pivot:
                right.append(num)
            else:
                equal.append(num)

        return self.quickSort(left) + equal + self.quickSort(right)

    def sortArray(self, nums: List[int]) -> List[int]:
        return self.quickSort(nums)

