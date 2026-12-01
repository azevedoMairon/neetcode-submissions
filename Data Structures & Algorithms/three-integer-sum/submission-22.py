class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []

        nums.sort()
        firstItem = nums[0]
        lastItem = nums[len(nums) - 1]

        if firstItem > 0 or lastItem < 0:
            return []

        triplets = []
        for i in range(len(nums)):
            pivot = nums[i]
            previousNumber = nums[i - 1]
            
            if pivot == previousNumber and i != 0:
                continue

            left = i + 1
            right = len(nums) - 1
             
            while left < right:
                sumResult = pivot + nums[left] + nums[right]
                if sumResult < 0:
                    left += 1
                    continue

                if sumResult > 0:
                    right -= 1
                    continue

                if sumResult == 0:
                    triplets.append([pivot, nums[left], nums[right]])

                    current_left = nums[left]
                    while left < right and nums[left] == current_left:
                        left += 1

                    current_right = nums[right]
                    while left < right and nums[right] == current_right:
                        right -= 1           

        return triplets      