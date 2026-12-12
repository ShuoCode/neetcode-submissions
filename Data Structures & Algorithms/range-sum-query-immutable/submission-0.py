class NumArray:

    def __init__(self, nums: List[int]):
        self.prefixSum = []
        sum = 0
        for num in nums:
            sum += num
            self.prefixSum.append(sum)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefixSum[right] - self.prefixSum[left - 1] if left else self.prefixSum[right]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)