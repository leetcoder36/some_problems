def canJump(nums) -> bool:

    dp = [None] * len(nums)
    
    dp[-1] = True
    i = len(dp) - 2

    while i >= 0:
        
        jump_size = nums[i]
        if jump_size == 0:
            dp[i] = False

        else:
            options = dp[i + 1: min(len(dp), i + jump_size + 1)]
            dp[i] = any(options)

        i -= 1
        print(dp)

    return dp[0]


print(canJump(nums=[3,2,1,0,4]))