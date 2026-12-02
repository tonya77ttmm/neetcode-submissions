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
        dp=[0]*num_houses
        dp[0]=nums[0]
        dp[1]=max(nums[0],nums[1])
        max_money=max(dp[0],dp[1])
        for i in range(2, num_houses):
            dp[i]=max(nums[i]+dp[i-2],dp[i-1])
        return dp[num_houses-1]
        