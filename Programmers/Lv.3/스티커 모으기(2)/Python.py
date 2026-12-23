def solution(sticker):
    answer = 0

    if len(sticker) == 1:
        return sticker[0]
    if len(sticker) == 2:
        return max(sticker)
    
    a = sticker[:-1]
    
    a_dp = [0] * len(a)
    a_dp[0] = a[0]
    a_dp[1] = max(a[0], a[1])
    
    for i in range(2, len(a)):
        a_dp[i] = max(a_dp[i-1], a_dp[i-2]+a[i])
        
    b = sticker[1:]
    
    b_dp = [0] * len(b)
    b_dp[0] = b[0]
    b_dp[1] = max(b[0], b[1])
    
    for j in range(2, len(b)):
        b_dp[j] = max(b_dp[j-1], b_dp[j-2]+b[j])
        
    answer = max(a_dp[-1], b_dp[-1])
        
    return answer
