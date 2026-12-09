class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = -float('inf')
        subarray_sum = 0
        
        for num in nums:
            subarray_sum = max(subarray_sum + num, num)
            max_sum = max(max_sum, subarray_sum)
        
        return max_sum