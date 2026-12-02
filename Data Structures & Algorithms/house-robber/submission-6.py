class Solution:
    def rob(self, nums: List[int]) -> int:
        #dp[i] starting from 0 to i, the maximum amout of money I can rob
        # dp[i]= max(nums[i]+dp[i-2],dp[i-1])
        #max= 
        if len(nums)<=1:
            return nums[0]
        if len(nums)<=2:
            return max(nums[0],nums[1])
        num_houses=len(nums)
        # dp=[0]*num_houses
        prev0=nums[0]
        prev1=max(nums[0],nums[1])
        current=0
        for i in range(2, num_houses):
            current=max(nums[i]+prev0,prev1)
            prev0=prev1
            prev1=current
        return current
        