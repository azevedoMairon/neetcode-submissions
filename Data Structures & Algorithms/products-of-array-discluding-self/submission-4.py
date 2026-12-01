class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        finalOutput = []
        
        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if i == j:
                    continue
                
                product = product * nums[j]
            finalOutput.append(product)
        return finalOutput
                


            
        