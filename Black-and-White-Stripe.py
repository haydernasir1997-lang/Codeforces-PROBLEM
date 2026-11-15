t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    s = input()
 
    window = s[:k].count('W')
    best = window
 
    for i in range(k,n):    
        if s[i] == 'W':
            window += 1
        if s[i-k] == 'W':
            window -= 1
 
        best = min(best, window)
    print(best)
