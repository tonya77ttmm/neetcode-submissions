class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)<=1:
            return nums[0]
        if len(nums)==2:
            return max(nums[0],nums[1])
        # if len >=3
        def helper(money):
            dp=[0]*len(money)
            #dp[i] represents the maximum amount of money i can rob starting from house 0 to house i
            dp[0]=money[0]
            dp[1]=max(money[0],money[1])
            for i in range(2, len(money)):
                dp[i]=max(money[i]+dp[i-2],dp[i-1])

            return dp[len(money)-1]
        return max(helper(nums[:-1]),helper(nums[1:]))

        
