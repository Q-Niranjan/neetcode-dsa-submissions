class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # sum = float('-inf')
        # for i in range(len(nums)):
        #     tempsum = 0
        #     for j in range(i,len(nums)):
        #         tempsum+=nums[j]
        #         sum = max(sum,tempsum)
            
        # return sum
        cur_sum,max_sum = nums[0],nums[0]
        for i in range(1,len(nums)):
            cur_sum = max(nums[i],cur_sum+nums[i])
            max_sum = max(max_sum,cur_sum)
        return max_sum

        