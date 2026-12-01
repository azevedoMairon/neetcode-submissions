class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        validIndexes = [0,0]

        while left <= len(numbers):
            while left < right:          
                sum_result = numbers[left] + numbers[right]

                if sum_result == target:
                    validIndexes[0] = left + 1
                    validIndexes[1] = right + 1

                    return validIndexes
                
                right -= 1
            
            left += 1
            right = len(numbers) - 1



