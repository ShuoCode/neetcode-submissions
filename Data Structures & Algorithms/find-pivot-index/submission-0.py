class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        sum = 0
        prefixSum = []
        length = len(nums)

        for num in nums:
            sum += num
            prefixSum.append(sum)

        for i in range(length):
            rightSum = prefixSum[length - 1] - prefixSum[i]  
            leftSum = prefixSum[i-1] if i > 0 else 0
            if leftSum == rightSum:
                return i
        
        return -1