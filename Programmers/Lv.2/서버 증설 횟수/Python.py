def solution(players, m, k):
    answer = 0
    add_server = [0] * len(players)
    
    for i in range(len(players)):
          
        n = players[i]//m

        start = max(0, i - k + 1)
        update_server = sum(add_server[start:i])

        if update_server < n:
            add = n - update_server
            
            add_server[i] = add
            answer += add
               
    return answer
